// Read the published release JSON from gh on stdin.
import { readFileSync } from 'node:fs';

const release = JSON.parse(readFileSync(0, 'utf8'));
if (release.isDraft !== false || !release.tagName || !release.url) {
  throw new Error('Expected a published GitHub release.');
}
if (!process.env.DISCORD_WEBHOOK_URL) {
  throw new Error('Set the DISCORD_WEBHOOK_URL Actions secret to announce releases.');
}
if (!URL.canParse(process.env.DISCORD_WEBHOOK_URL)) throw new Error('Invalid Discord webhook URL.');
const endpoint = new URL(process.env.DISCORD_WEBHOOK_URL);
if (!['discord.com', 'discordapp.com'].includes(endpoint.hostname) ||
    endpoint.protocol !== 'https:' || !/^\/api\/webhooks\/\d+\/[\w-]+\/?$/.test(endpoint.pathname)) {
  throw new Error('Use the Discord webhook URL copied from the channel, without /github.');
}
endpoint.searchParams.set('wait', 'true');

const language = process.argv[2];
if (!['en', 'ru'].includes(language)) throw new Error('Choose a changelog language: en or ru.');
const sections = { en: [], ru: [] };
let current;
for (const line of (release.body || '').split(/\r?\n/)) {
  if (/^## (?:English|EN)\s*$/i.test(line) || /^# HafenGo v?\d+(?:\.\d+)+\s*$/.test(line)) current = 'en';
  else if (/^## (?:Русский|По-русски|RU)\s*$/i.test(line)) current = 'ru';
  else if (/^#{1,2}\s/.test(line)) current = undefined;
  else if (current) sections[current].push(line);
}
const notes = sections[language].join('\n').trim();
if (!notes) throw new Error(`Missing ${language} release notes. Check the language headings.`);
const payload = {
  content: `**HafenGo ${release.tagName}**\n<${release.url}>`,
  allowed_mentions: { parse: [] },
};
const request = { method: 'POST', redirect: 'error', signal: AbortSignal.timeout(30000) };
if (notes.length <= 4096) {
  payload.embeds = [{ description: notes }];
  request.headers = { 'Content-Type': 'application/json' };
  request.body = JSON.stringify(payload);
} else {
  const form = new FormData();
  form.set('payload_json', JSON.stringify(payload));
  form.set('files[0]', new Blob([notes], { type: 'text/plain;charset=utf-8' }), 'changelog.md');
  request.body = form;
}

const response = await fetch(endpoint, request);
if (!response.ok) throw new Error(`Discord announcement failed (HTTP ${response.status}).`);
const message = await response.json();
if (!message.id) throw new Error('Discord returned no message ID. Check the channel before retrying.');
console.log(`Discord announcement delivered: message ${message.id}`);
