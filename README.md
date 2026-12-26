# Python API Quality Lab

**Darius Simmons · Python · Flask · Automated testing**

Four AI-assisted learning projects about checking software behavior. Start with the [code review](review) for a reproducible defect, two failing tests and a narrowly scoped fix. The other projects grew out of Maestro College coursework. These are local demonstrations with sample data.

| Project | Question | Evidence |
| --- | --- | --- |
| [Content checker](review) | Can a malformed URL pass a hostname check? | [Two failures](review/before.txt) → [seven passing tests](review/after.txt) |
| [Async benchmark](async) | What does overlapping three independent requests save? | [3.084 s sequential vs 1.027 s concurrent](async/TIMINGS.md) in the original local lab |
| [Recipe gateway](services/ARCHITECTURE.md) | Can a profile stay available during an outage? | [Reproduce a full and partial response](services/demo.sh) |
| [Tasks API](tasks) | Does a new record survive a second request? | [Migration](tasks/migrations/versions/6aa68566b708_create_tasks.py) and a POST/GET smoke test |

## Review a concrete defect

Python's URL parser can return a valid hostname even when the port is invalid. The [original checker](review/original_checker.py) accepted both an alphabetic port and port 70000. The [revision](review/check_queue.py) reads the parsed port inside the existing exception handler, so either input is flagged for repair. Port 8443 remains valid. No network access or dependencies are needed for this exercise.

```sh
cd review
python3 test_regression.py original  # expected: two failures in three tests
python3 -m unittest -v test_queue test_regression
python3 check_queue.py              # compare with report.json
```

The original eight-record fixture still yields five repairs and three editorial reviews. Syntax checks cannot establish that a link works or that content is accurate.

## Reproduce the API demonstrations

Use a separate Python virtual environment per project. Run one demo at a time because the benchmark and the gateway both use port 5001.

* **Async:** In the async folder, run `python3 -m pip install -r requirements.txt` and `python3 fixture.py`. In a second terminal using the same environment and directory, run `python3 benchmark.py` and `python3 test_breakfast.py`. The fixture recreates one-second waits. Timings vary by machine. The original timings are illustrative, not a production performance claim.
* **Services:** Follow the [setup notes](services/ARCHITECTURE.md). A missing list is represented by null and a missing-field marker. A successful empty result is an empty array.
* **Tasks:** Follow the [setup and sample requests](tasks/README.md). Use the blank environment template to create local settings. Keep credentials private.

## Scope and authorship

AI tools assisted with implementation, regression testing and documentation. The examples are intended for technical review. They do not represent paid client work or production deployments.
