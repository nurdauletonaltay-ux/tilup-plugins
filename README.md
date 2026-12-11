# TilUp plugins · 1.0.0

Скилл для сборки экранов TilUp в Figma. [Открыть Home](https://www.figma.com/design/oIGzTvkLMeHR3gSyQ4Dlag?node-id=39-462).

В Figma: 3 страницы, 48 UX-референсов, 10 новых веб-экранов, 69 переменных, 9 текстовых стилей, 15 семейств UI-компонентов и 9 иконок. Компоненты пока локальные (UNPUBLISHED). Safari показывает, что публикация библиотеки требует Professional; платный план не подключался. Межфайловый импорт требует публикации библиотеки. Эти макеты не являются работающим сайтом.

## Установка из этой папки

Откройте Claude Code и выполните (локальный marketplace не требует GitHub):

```text
/plugin marketplace add /Users/nurdauletonaltaj/Documents/Codex/2026-12-11/ux-research-aimakhanov-yerkebulan-oct-6/outputs/tilup-plugins
/plugin install tilup@tilup-plugins
```

Затем перезапустите Claude Code. Для работы с Figma нужен подключённый официальный Figma MCP. Имя после @ — **tilup-plugins**, имя плагина — **tilup**.

Если Claude Code отсутствует, сам архив не устанавливает приложение. В Codex можно установить папку `plugins/tilup/skills/tilup-design-system` в личный каталог skills; правила совместимы, но необходимые Figma-инструменты подключаются отдельно.

## Установка из GitHub

Репозиторий Private: https://github.com/nurdauletonaltay-ux/tilup-plugins . Для установки нужен доступ этого GitHub-аккаунта и настроенная авторизация Git.

```text
/plugin marketplace add nurdauletonaltay-ux/tilup-plugins
/plugin install tilup@tilup-plugins
```

На этом компьютере скилл уже скопирован в личные каталоги Claude и Codex. Полная установка marketplace через `/plugin` ещё не запускалась: CLI Claude Code не найден в PATH. Если затем устанавливаете плагин, сначала уберите личную копию скилла из загрузки, чтобы не подключать его дважды.

## Обновление

Измените правила и catalog JSON, повысьте версию в `plugin.json` и description, добавьте changelog. После публикации: `/plugin marketplace update tilup-plugins`, `/plugin update tilup@tilup-plugins`, перезапуск Claude Code.

## Проверка

```sh
python3 scripts/validate_package.py
```

Каталог экспортирован 11.12.2026. `screen-audit.json` содержит фактические размеры и количество экземпляров. Макеты проверены снимками и геометрией; интервью и пользовательские тесты не проводились. Широкие веб-экраны не объявлены мобильными.
