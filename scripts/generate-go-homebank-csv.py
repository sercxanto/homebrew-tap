"""Generate a Homebrew formula from GoReleaser release checksums."""
import pathlib
import re
import sys

tag, checksums_path, output_path = sys.argv[1:]
if not re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", tag):
    raise SystemExit("Expected stable vX.Y.Z tag")
checksums = {}
for line in pathlib.Path(checksums_path).read_text().splitlines():
    digest, filename = line.split(maxsplit=1)
    filename = filename.lstrip("*")
    if not re.fullmatch(r"[0-9a-fA-F]{64}", digest) or filename in checksums:
        raise SystemExit("Invalid or duplicate checksum")
    checksums[filename] = digest.lower()
lines = [
    "class GoHomebankCsv < Formula",
    '  desc "Convert bank CSV exports to HomeBank transaction format"',
    '  homepage "https://github.com/sercxanto/go-homebank-csv"',
    f'  version "{tag[1:]}"',
    '  license "MIT"',
]
for platform, archive_os in (("macos", "Darwin"), ("linux", "Linux")):
    lines += ["", f"  on_{platform} do"]
    for cpu, archive_arch in (("intel", "x86_64"), ("arm", "arm64")):
        filename = f"go-homebank-csv_{archive_os}_{archive_arch}.tar.gz"
        lines += [
            f"    on_{cpu} do",
            f'      url "https://github.com/sercxanto/go-homebank-csv/releases/download/{tag}/{filename}"',
            f'      sha256 "{checksums[filename]}"',
            "    end",
        ]
    lines += ["  end"]
lines += [
    "", "  def install", '    bin.install "go-homebank-csv"', "  end",
    "", "  test do",
    '    assert_match "MoneyWallet", shell_output("#{bin}/go-homebank-csv list-formats")',
    "  end", "end", "",
]
output = pathlib.Path(output_path)
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text("\n".join(lines))
