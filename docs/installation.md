# Установка Sales Master

Sales Master — отображаемое имя. Идентификаторы плагина и скилла — `okk-call-review`, имя репозитория может отличаться. В командах замените `OWNER/REPO` на владельца и название GitHub-репозитория из ссылки пользователя. Команды выполняются на компьютере или в рабочей среде получателя.

## Перед установкой

Выберите один вариант ниже. Проверьте наличие подходящей команды и права на установку в выбранной среде. Содержимое плагина находится в [plugins/okk-call-review](../plugins/okk-call-review/), скилл — в [skills/okk-call-review](../plugins/okk-call-review/skills/okk-call-review/). В папке скилла должны быть `SKILL.md`, `references/` и `scripts/transcript_metrics.py`. Сохраните их вместе. Если уже установлена версия с тем же именем, проверьте её источник и версию перед заменой.

## Codex CLI или Codex на компьютере

Проверьте `codex plugin add --help`. Если команда доступна:

```sh
codex plugin marketplace add OWNER/REPO
codex plugin add okk-call-review@sales-master
codex plugin list --marketplace sales-master --json
```

Если источник уже добавлен, проверьте его в `codex plugin marketplace list`. Для новой версии используйте обновление источника `codex plugin marketplace upgrade sales-master` и проверьте список плагинов после обновления. При совпадении имени источника с другим репозиторием не заменяйте его.

Когда CLI умеет добавлять источник, но не умеет ставить плагин, откройте список плагинов в настольном приложении, выберите источник **Sales Master**, затем установите **Sales Master**. Начните новый сеанс, если список в текущем сеансе не обновился. В новом чате выберите Sales Master в меню плагинов или вызовите скилл `$okk-call-review`, если он доступен в списке скиллов. [Документация Codex](https://developers.openai.com/plugins/build/plugins)

Если доступна только установка скиллов, используйте раздел «Другие агенты» с `--agent codex`. При ручной установке положите всю папку `okk-call-review` в `~/.agents/skills/` для установки пользователю либо в `.agents/skills/` в выбранном проекте.

## Claude Code на компьютере

```sh
claude plugin marketplace add OWNER/REPO
claude plugin install okk-call-review@sales-master
claude plugin list
```

В интерактивном Claude Code есть команды `/plugin marketplace add OWNER/REPO` и `/plugin install okk-call-review@sales-master`. После установки выберите команду скилла из меню `/`, обычно `/okk-call-review:okk-call-review`, или откройте новый сеанс при необходимости. [Документация Claude Code](https://code.claude.com/docs/en/plugins/create-marketplace)

Если доступна только установка скиллов, используйте `--agent claude-code` или скопируйте всю папку `okk-call-review` в `~/.claude/skills/` для установки пользователю. Для текущего проекта используйте `.claude/skills/`. В этом варианте команда скилла обычно `/okk-call-review`. [Размещение скиллов Claude Code](https://code.claude.com/docs/en/skills#choose-where-skills-load)

## Gemini CLI

```sh
gemini skills install https://github.com/OWNER/REPO.git --path plugins/okk-call-review/skills/okk-call-review --scope user
gemini skills list
```

Для одного проекта вместо `user` используйте `workspace`. Если установщик запросит подтверждение источника, передайте шаг пользователю. В Gemini CLI обновите список через `/skills reload`, если требуется. [Документация Gemini CLI](https://geminicli.com/docs/cli/skills/)

## Cursor и другие агенты с Agent Skills

Если уже установлен GitHub CLI с командой `gh skill install`, выберите имя **текущего** агента. Пример для Cursor:

```sh
gh skill install OWNER/REPO plugins/okk-call-review/skills/okk-call-review --agent cursor --scope user
gh skill list --agent cursor
```

Для Codex, Claude Code или Gemini CLI вместо `cursor` используйте `codex`, `claude-code` или `gemini-cli`. Чтобы ограничить установку текущим репозиторием, запустите команду из него с `--scope project`. Установку можно закрепить на теге или коммите, уже существующем в источнике, через `--pin`. При отсутствии GitHub CLI скачайте репозиторий и скопируйте папку скилла целиком в каталог, указанный в документации вашего агента. [GitHub CLI](https://cli.github.com/manual/gh_skill_install)

## ChatGPT в браузере и другие обычные чаты

Ссылка на GitHub не устанавливает плагин в веб-аккаунт. Если получателю доступна загрузка скиллов, в ChatGPT откройте **Plugins → Skills → Add → Upload from your computer** и загрузите [ZIP скилла](../downloads/sales-master-skill-1.2.4.zip). Откройте новый чат и проверьте, что скилл виден. [Справка ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

Если отдельная установка недоступна, приложите [текст методики](../OKK-metodika-1.2.4.txt) вместе с расшифровкой или письмом в свой личный чат и попросите применить его. Так ОКК работает в пределах чата. Если среда не может запустить проверяемый подсчёт, количественные метрики по тексту могут быть недоступны.

## Проверка

Откройте [проверочный пример](verification.md). Сначала убедитесь, что приложение видит установленный плагин или скилл. Затем сравните ответ на вымышленный звонок с проверяемыми фактами. Сообщите отдельно о том, что установлено, и о результате проверки.
