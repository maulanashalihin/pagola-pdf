class BloodBrowser < Formula
  desc "Headless browser for HTML/CSS-to-PDF rendering (Blood)"
  homepage "https://github.com/context-dot-dev/blood-browser"
  license "MIT"

  on_macos do
    depends_on arch: :arm64

    on_arm do
      url "https://github.com/context-dot-dev/blood-browser/releases/download/v0.1.12/blood-browser-macos-arm64.gz"
      sha256 "e8fdd3185fa9eb95e19add2e6353cba49a078b5eebcf002f58f352f638d185bd"
    end

    # No prebuilt macOS x64 engine asset yet; this URL only lets brew load
    # the formula on Intel Macs (installation is refused above).
    on_intel do
      url "https://github.com/context-dot-dev/blood-browser/releases/download/v0.1.12/blood-browser-macos-arm64.gz"
      sha256 "e8fdd3185fa9eb95e19add2e6353cba49a078b5eebcf002f58f352f638d185bd"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/context-dot-dev/blood-browser/releases/download/v0.1.12/blood-browser-linux-arm64.gz"
      sha256 "8280d911ca4b123d770bdae730066028b949377da358ce9e8a40d217397af449"
    end

    on_intel do
      url "https://github.com/context-dot-dev/blood-browser/releases/download/v0.1.12/blood-browser-linux-x64.gz"
      sha256 "8671c280575f8b568869f02c2dc51c84338bcbe4a8cd6ff359641ea9d3a6fd2c"
    end
  end

  def install
    # Upstream ships a single gzipped binary per platform (not a tarball).
    require "zlib"
    bin.mkpath
    File.open(cached_download) do |gz|
      Zlib::GzipReader.wrap(gz) do |reader|
        (bin/"blood-browser").binwrite(reader.read)
      end
    end
    (bin/"blood-browser").chmod 0755
  end

  test do
    assert_match version.to_s, shell_output("#{bin}/blood-browser version")
  end
end
