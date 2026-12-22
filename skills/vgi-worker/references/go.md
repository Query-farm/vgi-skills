# Go

Go 1.26+. Use `go get github.com/Query-farm/vgi-go/vgi@v0.39.0` and commit go.mod/go.sum.

The [Query Farm FlatBuffers release](https://github.com/Query-farm/flatbuffers/releases/tag/v25.12.20-queryfarm.1)
includes the [Go builder fix](https://github.com/google/flatbuffers/pull/9414) for
Arrow IPC schemas that combine dictionary fields with metadata. Go does not
inherit dependency replacements. Keep this line in the worker's own `go.mod`
for every transport and run `go mod tidy` after changing it.

```text
replace github.com/google/flatbuffers => github.com/Query-farm/flatbuffers v25.12.20-queryfarm.1+incompatible
```

Use `NewWorker(WithCatalogName(...))`, register functions, then `RunStdio()` as in the tagged README. Build the binary before the SQL check and put its path in the verifier's worker argv.

Follow Arrow allocator/record ownership and release rules. A separate Arrow fork replacement is needed for shared memory; start with stdio unless shared memory was requested.

Read the current scalar/table interfaces and real examples here:
- https://github.com/Query-farm/vgi-go/blob/v0.39.0/README.md
- https://query.farm/vgi/docs/go/
