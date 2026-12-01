# Python

Use Python 3.14 for these protocol 3.4 examples. Install the distribution `vgi-python==0.55.2`, import `vgi`. A standalone script can carry PEP 723 inline dependencies for `uv run`. A project can use `uv add vgi-python==0.55.2` and commit its lockfile.

SDK 0.55.2 declares Python 3.13 support, but native SQL binding failed there with a `BindRequest` / `super(type, obj)` error during release validation. The same queries pass on Python 3.14. Select a compatible isolated interpreter; do not patch installed SDK files or downgrade the protocol.

```python
from typing import Annotated
import pyarrow as pa
import pyarrow.compute as pc
from vgi import Param, Returns, ScalarFunction, Worker
from vgi.catalog import Catalog, Schema

class Double(ScalarFunction):
    @classmethod
    def compute(cls, value: Annotated[pa.Int64Array, Param()]) -> Annotated[pa.Int64Array, Returns()]:
        return pc.multiply_checked(value, 2)

class Demo(Worker):
    catalog = Catalog(name="demo", schemas=[Schema(path=["main"], functions=[Double])])

if __name__ == "__main__":
    Demo().run()
```

Current releases use `Schema(path=["main"])` and client `schema_path=["main"]`. Older website examples use `name` / `schema_name`. Follow the selected release.

For table functions and catalogs, read the tagged example and exact installed signatures:
- https://github.com/Query-farm/vgi-python/blob/v0.55.2/examples/calc_worker.py
- https://query.farm/vgi/docs/python/
- Registry: https://pypi.org/project/vgi-python/0.55.2/

Do not use unbounded per-row network calls in `compute`. For external libraries, lock their versions and test their null/error behavior. Keep application logs on stderr.
