# siphash

SipHash for Foundation programs: a fast hash of short data with a secret key, made for tables in memory. Without
the key nobody can find many texts that fall into the same place. It is written in Foundation alone.

- `Sum` returns SipHash-2-4 as a number, and `SumText` does it for a text.
- `SumFast` returns SipHash-1-3, which many languages use for their tables.
- `SumWide` returns the form with 16 bytes.
- `KeyOf` reads a `Key` from its 16 bytes.

It is no digest for files and no way to keep passwords. Use [blake3](https://github.com/mirkobrombin/foundation-blake3)
or [password](https://github.com/mirkobrombin/foundation-password) for those.

## Use

```
dependency siphash ^0.1.0 registry foundation
```

```foundation
import siphash

fn placeOf(key siphash.Key, name String, places u64) u64 {
    siphash.SumText(key, name) % places
}
```

`gen/main.py` prints the test vectors of [the authors](https://github.com/veorq/SipHash). The fast form is compared
with Python, which hashes its own bytes with it.

## License

MIT OR Apache-2.0.
