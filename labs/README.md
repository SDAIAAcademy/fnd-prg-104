# The labs

Sixteen labs, one per session, each a page in this folder (`D<day>_<session>_*.html`). They all
work on `regtidy`, the case organiser's small library, and run on your own computer with uv and
git; no lab needs an account, a hosted service or a model.

## Starting and checking a lab

From the course folder:

    uv run labs/kit/lab.py list              # the labs and which ones you started
    uv run labs/kit/lab.py start 3.1         # a fresh folder: ../regtidy-labs/3.1/regtidy
    uv run labs/kit/lab.py check 3.1         # is the evidence of the lab there?
    uv run labs/kit/lab.py start 3.1 --discard   # throw your 3.1 folder away and start again

The workspace is `regtidy-labs` beside the course folder; set `REGTIDY_WS` or pass `--ws` to put
it elsewhere. Each lab folder is a git repository whose first commit is the start, made by
"Course Kit" with a fixed date, so its commit ids are the same on every computer. Labs 3.3, 3.4 and
4.3 also start with a branch made by another participant label.

Every lab starts from a supplied state, so you never depend on your own result of an earlier lab:
the library in `kit/library/`, the reference work of every earlier lab (`solutions/<lab>/`), the
changes the course makes between labs (`kit/after/<lab>/`), the fake results service from Lab 1.3
on (`kit/fakes/`), and the lab's own files (`kit/start/<lab>/`).

Checks run your tests on the library as the specification describes it (they must pass) and on
broken copies of it (they must fail). They print one line per piece of evidence, then PASS or
NOT DONE YET.

## What is in this folder

| Path | What it is |
|---|---|
| `D*.html` | the lab pages |
| `kit/lab.py`, `kit/checks.py`, `kit/common.py` | the kit: start, check, list |
| `kit/ci_local.py` | the local CI runner of Labs 4.3 and 4.4 |
| `kit/library/` | regtidy 0.3.0 as the volunteers left it, with its data |
| `kit/fakes/` | the fake of the timing contractor's results service (Vendor T) |
| `kit/start/`, `kit/after/` | the files each lab starts with, and the course's changes between labs |
| `kit/review_checklist.md` | the review checklist of Labs 3.3 and 3.4 |
| `solutions/` | the reference work of every lab, `run.py`, and `answer_key.md` |
| `_tools/` | the scripts that generate the data, the overlays, the slides' examples, the practice bank (`make_bank.py`, the source of `assessments/bank.json`) and its statistics |

## Running the reference solutions

    uv run labs/solutions/run.py 2.1          # one lab
    uv run labs/solutions/run.py all          # all sixteen, in a temporary workspace

Each lab is started by the kit, the reference files are copied over the start, the lab's command
steps are done (a build, a lock, a tag), the work is committed as "Participant A", and the lab's
check runs. Labs 1.1, 2.1, 3.3 and 4.2 also run the check on the untouched start, which must say
NOT DONE YET. On the build machine the whole run took a few minutes; the times printed depend on
the machine and on uv's cache.

## The data

All data is synthetic, made by `_tools/prepare_data.py` with a fixed seed: registration codes
(`REG-K00412`), bibs (`BIB-A0412`), events (`EV-26A`, `EV-26B`), and pseudo-names made of
eleven invented words. There are no phone numbers, identity numbers, card numbers or real e-mail addresses.
The only token-like values start `fprg104_demo_` and are invented.
