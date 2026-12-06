# post-quantum-encryption-python

With the concern that quantum computers on the one hand can factor to find large primes quickly (too quickly for the purposes of cryptography) and AI on the other hand may or many not having solved [P vs. NP](https://en.wikipedia.org/wiki/P_versus_NP_problem) or the [Riemann Hypothesis](https://en.wikipedia.org/wiki/Riemann_hypothesis) which is about predicting the distribution of primes computer scientists and those who depend on them are justifiably concerned.

Fear not. Smart people have been working on alternative `Post Quantum Encryption` e.g., identifing mathmatical problems that are not aminable to being cracked by quantum computing or overly dependant on random numbers (these can't be eleminiated but the most worrying aspects can be addressed).

Most programming lanagauges, have standards based cypher suites that use different kinds of math thought to be resistant, it turns out these have been around for quite a while, are proven, and available to most useful programming languages. Most of the serious implementations are written in RUST and so are memory safe and more likely to be provable correct and then made available via interfaces to other programming languages such as PYTHON

See: [Cryptography](https://pypi.org/project/cryptography/)

## Why this code?

I found the documentation a bit ...

So I wrote a wrapper I could use relatively friction free for my use cases, with unit tests and documentation.

It is [MIT](./LICENSE) so have at it. Pull requests and bug reports welcome.

## Unit Tests

```powershell
uv sync
.venv\scripts\activate.ps1
.\test_all.ps1 -showOutput $True
```

* [Unit Test Code](tests\test_crypto.py)

See the unit tests of how to use each of the methods on the library `PostQuantum`

## Generate documentation

```powershell
uv sync
.\make.ps1 clean
.\make.ps1 html
start docs\build\html\index.html
```

