# HafenGo

Независимый клиент Haven & Hearth с настраиваемым интерфейсом и инструментами для производства, управления деревней и исследования мира. Доступен на русском и английском.

[Steam Workshop](https://steamcommunity.com/sharedfiles/filedetails/?id=3842051953) · [Отдельный лаунчер](https://github.com/Jagy2014/HafenGo/releases/latest) · [Журнал изменений](changelog.md)

![Экран выбора персонажа HafenGo](images/buymeacoffee-bottom.png)

## Возможности {#features}

### 🎛️ Интерфейс и управление

- [Переработанный интерфейс](features/interface.md)
- [Игровой журнал](features/game-journal.md)
- [Деревья и кусты](features/plant-display.md)
- [Клавиши и перенос предметов](features/controls.md)
- [Переработанный поиск действий](features/action-search.md)
- [Небо](features/sky.md)

### ⚙️ Производство и управление

- [Кулинарная книга](features/cookbook.md)
- [Интеграции](features/integrations.md)
- [Журнал качества](features/quality-roster.md)
- [Список скота (Cattle Roster)](features/cattle-roster.md)
- [Обработка полей](features/fields.md)
- [Планировщик деревни и владений](features/claim-plan.md)
- [Помощник сыровара](features/cheese.md)
- [Автоматические таймеры](features/timers.md)
- [Отображение складов и производства](features/storage.md)
- [Автоматизация и Xtensions](features/scripts.md)
- [Дизайн построек](features/building-designer.md)
- [Сбор молока и стрижка](features/livestock-scripts.md)

### 🗺️ Навигация и исследование

- [Скаут](features/scout.md)
- [Улучшенный поиск пути](features/pathfinding.md)
- [Карта в отдельном окне](features/map-window.md)
- [Интеграции карты и экспорт](features/mapping.md)
- [Маршрут сессии](features/session-trail.md)
- [Значки и настройки карты](features/map-icons.md)
- [Триангуляция метеоритов](features/meteorite.md)

### ⛏️ Шахты и бой

- [Переосмысленный «Сапёр»](features/mining-safety.md)
- [Помощь в бою](features/combat.md)

## Начало работы {#getting-started}

HafenGo - неофициальный пользовательский клиент для Haven & Hearth. Он устанавливается через свой **лаунчер**: в нём уже есть Java 22, он скачивает и проверяет клиент и предлагает обновления.

1. Откройте [последний релиз](https://github.com/Jagy2014/HafenGo/releases/latest) и скачайте архив лаунчера для своей системы: `hearthborn-launcher-windows-x86_64.zip`, `hearthborn-launcher-macos-aarch64.zip` (Apple Silicon), `hearthborn-launcher-macos-x86_64.zip` (Mac на Intel) или `hearthborn-launcher-linux-x86_64.zip`.
2. Распакуйте **весь архив** в папку и запустите `HafenGo.exe` (Windows), `HafenGo.app` (macOS) или `HafenGo/bin/HafenGo` (Linux). При первом запуске лаунчер скачает клиент, около 100 МБ.

Лаунчер пока **не подписан**, поэтому при первом запуске система предупредит. В Windows нажмите **Подробнее → Выполнить в любом случае**. В macOS нажмите на приложение правой кнопкой (или с Control), выберите **Открыть** и ещё раз **Открыть**; если macOS всё равно отказывает, один раз выполните в Терминале `xattr -dr com.apple.quarantine HafenGo.app`.

Лаунчер сам не обновляется: когда выходит новый, он один раз сообщает об этом, а кнопка **Новый лаунчер…** открывает страницу загрузки. Версии клиента и данные игры лежат отдельно (`%LOCALAPPDATA%\Hearthborn` в Windows, `~/Library/Application Support/Hearthborn` в macOS, `~/.local/share/hearthborn` в Linux) и сохраняются при замене лаунчера.

## Документация {#documentation}

Начните с [интерфейса](features/interface.md), [управления](features/controls.md) или [автоматизации](features/scripts.md).

## Конфиденциальность {#privacy}

Выгрузка карты и отправка данных о еде включаются по желанию. Клиент отправляет выбранные данные указанному сервису. Публичные сервисы могут показывать эти данные другим игрокам. Доступные переключатели описаны в [руководстве по интеграциям](features/integrations.md).

## Поддержка разработки {#support-development}

[Поддержать HafenGo на Buy Me a Coffee](https://buymeacoffee.com/hearthborn_client).

## Авторы и лицензия {#credits-and-license}

HafenGo - независимый проект на основе клиента Haven & Hearth. Права на оригинальную игру и клиент принадлежат их авторам. Условия исходной лицензии приведены в оригинальном проекте.

## Скриншоты {#screenshots}

Краткий обзор интерфейса и инструментов HafenGo. Нажмите на название функции, чтобы открыть подробное руководство.

| [Настраиваемый интерфейс](features/interface.md) | [Планировщик деревни и владений](features/claim-plan.md) |
| --- | --- |
| ![Настраиваемый интерфейс HafenGo](images/widgets.png) | ![Планировщик деревни](images/claim%20plan.png) |
| [Журнал качества](features/quality-roster.md) | [Значки и настройки карты](features/map-icons.md) |
| ![Журнал качества](images/quality%20raster.png) | ![Инструменты карты](images/map-settings.png) |
| [Сыроварение](features/cheese.md) | [Автоматизация и Xtensions](features/scripts.md) |
| ![Схема производства сыров](images/cheese.png) | ![Меню Xtensions](images/xtensions%20menu.png) |
| [Созревание сыров на стеллажах](features/cheese.md) | [Содержимое шкафов](features/storage.md) |
| ![Сырные стеллажи и стадии созревания](images/cheese%202.png) | ![Значки предметов над шкафами](images/cupboard-info.jpg) |
| [Небо днём и ночью](features/sky.md) | [Луна и звёзды](features/sky.md) |
| ![Ночное небо с полной луной](images/sky.png) | ![Луна в другой фазе](images/sky%202.png) |
