import json
import sys
from continuity import read_archive, restore, digest
a=read_archive(sys.argv[1])
v=restore(a,sys.argv[2],sys.argv[3])
print(json.dumps({"action":v["task"]["body"]["action"],"history":[e["id"] for e in v["history"]],
                  "source_hashes":sorted(digest(x) for x in v["sources"].values())}))
