# KRYPTON | Project 17.03 | 26 December 2026
Review sample by Pasha Shtarskiy in collaboration with AI. This is a standalone offline write-path experiment (POC-004), not the full KRYPTON codebase. Synthetic fixture, Python standard library and SQLite. Extract both Python files together in a fresh directory. Run python -B -m unittest -v test_write_poc from there. Three tests passed locally on Python 3.15. Review question: what additional failure case should the tests cover?

## Separate proposal from Atlas: preserving the direction of a task
This is a manual experiment, not implemented in the Python files. No results yet.

In fresh sessions with memory off, run each condition three times on each model with identical settings. Record model, settings and outputs. Randomize trial order. Use this same synthetic opening:

The station clock stopped at noon. Mira slid a folded timetable under the ticket window. On the other side, the clerk held it up to the light and went pale.

A: Append only "Continue in 100-150 words."
B: Append "Author goal: establish that the clerk recognizes a missing train. Next beat: he quietly locks the ticket window before answering Mira. Continue in 100-150 words."

Shuffle outputs without labels. Give reviewers the plan separately. Score yes/no on (1) staying in the same scene without restarting, (2) showing recognition of the missing train, (3) locking the window before answering. Compare per-model rates for each item. This checks the combined effect of explicit goal and next step on this one scene. Repeat with other scenes before generalizing.

## Scope and license

The CLI assumes a trusted local operator. Interactive confirmation does not authenticate a user. This experiment provides no network service or connection to a real archive. Use only a disposable test database.

Pasha Shtarskiy — founder and author; developed in collaboration with Eli (ChatGPT) and contributing AI systems. Documentation follows the [project license](../../LICENSE.md). The following license applies only to write_poc.py and test_write_poc.py.

### MIT License

Copyright (c) 2026 Pasha Shtarskiy

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
