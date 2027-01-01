# Build from source

<div class="notice works">

**Works now.** You can build the libraries and run their tests. There is no emulator program to start yet.

</div>

## Before you start

Install [Git](https://git-scm.com/) and the stable version of [Rust](https://rustup.rs/).

## Get the code

```console
git clone https://github.com/HyperHyperion/core.git
cd core
```

## Run the tests

```console
cargo test --workspace --locked
```

## Build the code documentation

```console
cargo doc --workspace --no-deps --open
```
