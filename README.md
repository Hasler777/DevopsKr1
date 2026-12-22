# Инструменты DevOps

Крутов Иван, группа ЭФБО-09-24. Курс 2026 года.

## Практические работы

| Работа | Материалы |
| --- | --- |
| №1. Git и SSH | [Обо мне](about_me.md) · [Цели](goals.md) |
| №2. Ветки и Pull Request | [Пет-проект](hobby.md) · [PR №2](https://github.com/Hasler777/DevopsKr1/pull/2) · [VS Code](ide_notes.md) · [Git и SVN](svn_comparison.md) |
| №3. История Git | [Калькулятор](calculator.py) · [Примеры](README_CALC.md) · [Подготовка к контрольной](kr_prep.md) |
| №4. Контрольная работа №1 | [Валидатор](validator.py) · [Тесты](test/test_validator.py) · [PR №1](https://github.com/Hasler777/DevopsKr1/pull/1) |

[Единый отчёт по практикам 1–4 (Word)](reports/DevOps-KR1-Krutov-1-4.docx) · [История Git](reports/) · [Утилита проверки контактов](practice-02/)

## Стек и проверка

Проект использует Git, GitHub и Python 3.10+. Docker входит в план следующих работ.
Из корня репозитория выполните

```bash
python3 -m pip install pytest
python3 -m pytest
```

## Упражнения по Git

В работе №3 ветки `main` и `practice-03/mirror` получают один и тот же коммит в одном репозитории. Для локальной проверки заголовков коммитов выполните `git config --local core.hooksPath .githooks`.
