# sercxanto/tap

A [Homebrew](https://brew.sh/) tap providing software for macOS and Linux.

## Available packages

| Package | Description |
| --- | --- |
| [fritzvcard](https://github.com/sercxanto/fritzvcard) | Convert vCard contacts to FRITZ!Box phonebook XML. |
| [go-homebank-csv](https://github.com/sercxanto/go-homebank-csv) | Convert bank exports to HomeBank transaction CSV format. |

The `go-homebank-csv` formula will become available after its first successful update workflow run.

## Installation

Install a package using its fully qualified name (replace `<package>` with a name from the table above):

```sh
brew install sercxanto/tap/<package>
```

The formulas install prebuilt binaries for your platform; no Go installation is required. See the linked project repositories for usage instructions and direct downloads.

## Upgrades

```sh
brew update
brew upgrade <package>
```

If you installed fritzvcard from the former `sercxanto/fritzvcard` tap, it keeps receiving updates.

## Formula maintenance

Automated GitHub Actions workflows check daily for new stable releases, verify release checksums, generate formulas, and test installation on macOS and Linux (Intel/AMD64 and ARM64). Formulas are published only after all tests pass.

To regenerate a formula manually, use the corresponding workflow in the [Actions tab](https://github.com/sercxanto/homebrew-tap/actions), or run:

```sh
gh workflow run update-<package>.yml --repo sercxanto/homebrew-tap
```

Pass `-f tag=vX.Y.Z` to regenerate a formula for a specific release.
