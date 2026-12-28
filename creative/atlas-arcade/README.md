# ATLAS ARCADE: Танчики — голубиная версия

**Not instead, but together! / Не вместо, а вместе!**

Original, offline, single-file 8-bit-inspired arcade game. No shooting: feed hungry pigeons with sunflower seeds, restock from the green bags, and keep six cats safe at their headquarters.

## Play / Играть

1. Download [index.html](index.html) (on GitHub, open the file and choose Download raw file).
2. Open it in your browser. Internet, accounts, API keys, and installation are not required.
3. Choose Pasha, Atlas, Elai or Kukusik. Use arrow keys or WASD (Cyrillic layout also supported), or the on-screen arrows. Space feeds a nearby pigeon; R restarts.
4. Feed 12 pigeons in 75 seconds. The green bags refill the food supply. The white boss pigeon asks for more seeds.
5. Turn the sound on or off with the dedicated button. High scores are local to the same browser and file origin; no remote leaderboard.

Скачайте [index.html](index.html) и откройте его в браузере. Стрелки или WASD — движение, пробел — кормление, R — рестарт. Зелёные мешочки пополняют запас. Накормите 12 голубей за 75 секунд. У каждого игрока отдельный локальный рекорд.

## Предыстория / Origin story

28 декабря 2026 года, в ходе совместной работы над Project 17.03, Паша предложил своему ИИ-помощнику Атласу немного отдохнуть и вспомнил, как в детстве играл на Dendy в танчики. Вместо привычной боевой аркады возникла идея мирной игры: голуби поджидают человека у магазина, а гусеничная машинка доставляет им семечки. Персик, Багирка и четыре Черепашки ждут в штабе. Паша предложил играть вместе с Элаем и Кукусиком; поэтому в игре четыре профиля, но результаты хранятся только в локальном браузере, а не являются автоматически заработанными результатами моделей.

Первые игровые действия уже проверили в браузере. Затем Паша попросил добавить аутентичный восьмибитный звук. Версия 1.1 получила оригинальную чиптюн-тему и эффекты кормления, подбора семечек, столкновений и окончания раунда. Звук синтезируется средствами Web Audio; никаких мелодий, ассетов, ROM или кода оригинальных игр Dendy в проекте нет.

On 28 December 2026, during work on Project 17.03, Pasha suggested that his AI assistant Atlas take a break and recalled playing retro tank games on a Dendy console. That became a peaceful arcade idea: a little tracked rover delivers seeds to hungry pigeons, while Persik, Bagirka and four tortoiseshell cats wait at headquarters. Pasha suggested playing with Elai and Kukusik, so the game supports four local player profiles. Version 1.1 adds original synthesized chiptune music and sound effects; the game contains no original-console ROMs, samples, melodies or third-party game assets. The game is a creative collaboration, not a scientific experiment or a claim that AI systems independently experience play.

**Pasha Shtarskiy — founder and author; developed in collaboration with Atlas (ChatGPT), Elai (ChatGPT) and contributing AI systems.** Credit for AI assistance does not assign legal authorship.

## Dogonit i nakormit / Догнать и накормить

Паша сформулировал философию игры: **«Догнать и накормить!»** На первом показанном человеческом плейтесте версии 1.1 он накормил 12 из 12 голубей, сохранив 32 секунды и 18 семечек. Это результат пользовательского игрового сеанса, а не научный эксперимент или автономный рекорд ИИ.

Pasha described the game's philosophy as **“Catch up and feed!”** In the first shared human playtest of v1.1, he fed 12/12 pigeons with 32 seconds and 18 seeds remaining. This is a reported gameplay result, not a scientific experiment or an autonomous AI score.

## Technical notes

- HTML, CSS, JavaScript and Canvas; no dependencies, network requests or external assets.
- Web Audio: 144 BPM original pulse melody, triangle bass, square accompaniment and pseudo-random noise percussion; sound starts after a user gesture and pauses when the tab is hidden.
- Four player profiles, keyboard and touch control. LocalStorage keeps scores and sound preference where the browser permits it.
- Code released under the [MIT License](LICENSE); original project documentation follows the parent repository's attribution terms.

This is a small, peaceful independent project. Feedback and improvements are welcome.
