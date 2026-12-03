class GoHomebankCsv < Formula
  desc "Convert bank CSV exports to HomeBank transaction format"
  homepage "https://github.com/sercxanto/go-homebank-csv"
  version "0.9.0"
  license "MIT"

  on_macos do
    on_intel do
      url "https://github.com/sercxanto/go-homebank-csv/releases/download/v0.9.0/go-homebank-csv_Darwin_x86_64.tar.gz"
      sha256 "7e61f2d6c926fcb3fb9d491545ed8d99985b9647b84132b4f94cfbefc78d065e"
    end
    on_arm do
      url "https://github.com/sercxanto/go-homebank-csv/releases/download/v0.9.0/go-homebank-csv_Darwin_arm64.tar.gz"
      sha256 "d7542c3c13f0f36daa522373d2b83fc36fa5e4799b9ad4996d0437ecba0c4c5b"
    end
  end

  on_linux do
    on_intel do
      url "https://github.com/sercxanto/go-homebank-csv/releases/download/v0.9.0/go-homebank-csv_Linux_x86_64.tar.gz"
      sha256 "dbcc8e545678798bf95f52d7369d2551f3453b83fab9bdab4297821460bd83be"
    end
    on_arm do
      url "https://github.com/sercxanto/go-homebank-csv/releases/download/v0.9.0/go-homebank-csv_Linux_arm64.tar.gz"
      sha256 "eabacba5cad515a1541821a858d89de38cce4bb0fabfee5a62ab602913205403"
    end
  end

  def install
    bin.install "go-homebank-csv"
  end

  test do
    assert_match "MoneyWallet", shell_output("#{bin}/go-homebank-csv list-formats")
  end
end
