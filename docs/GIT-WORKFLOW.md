# Работа с Git

## Установка и настройка

Проверка установленного Git: `git --version` (git version 2.56.0.windows.4).

Настройки выполнены локально для этого репозитория, глобальные настройки других проектов не менялись:

```bash
git config user.name kostya2857
git config user.email 257004177+kostya2857@users.noreply.github.com
```

Использован GitHub noreply-email, личный адрес не публикуется в коммитах.

## Реальные этапы истории

1. Создана исходная структура с `index.html`, `style.css`, README и настройками файлов.
2. Выполнены `git init -b main`, `git add` и первый коммит `Create project structure with HTML and CSS`.
3. Команда `git switch -c КТ` создала ветку с точным названием из задания.
4. В ветке `КТ` добавлена адаптация существующего сайта FORM / TYPE: семь страниц, локальные 3D-ассеты, CSS и JavaScript.
5. Проверены ссылки и ресурсы, добавлена документация работы с Git.

Историю можно посмотреть командами:

```bash
git log --graph --oneline --all --decorate
git branch -avv
git show КТ:index.html
git show КТ:style.css
```

## Основная ветка и слияние

После готовности содержимого выполняются:

```bash
git switch main
git merge --no-ff КТ -m "Merge КТ: integrate FORM TYPE website"
```

`--no-ff` сохраняет отдельный merge-коммит с двумя родителями: исходная структура в main и готовая версия в КТ. Искусственные конфликты не создаются.

## Публикация

```bash
git remote add origin https://github.com/kostya2857/form-type-studio.git
git push -u origin main
git push -u origin КТ
```

В Settings → Pages источник: Deploy from a branch, ветка main, папка / (root).

Адрес после публикации: https://kostya2857.github.io/form-type-studio/

Включение Pages и наличие публичного URL проверяются отдельно. Само наличие ссылки в README не доказывает публикацию.

## Связь контрольных точек

Сайт шрифтовой студии сохраняет результат предыдущей работы. Этот репозиторий добавляет управление версиями и независимую публикацию на GitHub Pages. Zero Block относится к исходному проекту Tilda и не выдаётся за нативную возможность HTML/CSS.
