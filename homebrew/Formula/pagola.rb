class Pagola < Formula
  desc "HTML templates + JSON data rendered to print-ready PDFs via blood-browser"
  homepage "https://github.com/maulanashalihin/pagola-pdf"
  license "MIT"

  depends_on "maulanashalihin/pagola/blood-browser"

  on_macos do
    depends_on arch: :arm64

    on_arm do
      url "https://github.com/maulanashalihin/pagola-pdf/releases/download/v0.12.0/pagola-pdf-0.12.0-darwin-arm64.tar.gz"
      sha256 "988a0e36f79f11e069c3c4fcdb04621e3c3109b32ad2c8c441a3bcb1190056d1"
    end

    # No prebuilt darwin-x64 release asset yet; this URL only lets brew
    # load the formula on Intel Macs (installation is refused above).
    on_intel do
      url "https://github.com/maulanashalihin/pagola-pdf/releases/download/v0.12.0/pagola-pdf-0.12.0-darwin-arm64.tar.gz"
      sha256 "988a0e36f79f11e069c3c4fcdb04621e3c3109b32ad2c8c441a3bcb1190056d1"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/maulanashalihin/pagola-pdf/releases/download/v0.12.0/pagola-pdf-0.12.0-linux-arm64.tar.gz"
      sha256 "6e7fd6cb59bc1143f0c7534ec31ed7add97ab078e014a0ce271c2cbfb05e805f"
    end

    on_intel do
      url "https://github.com/maulanashalihin/pagola-pdf/releases/download/v0.12.0/pagola-pdf-0.12.0-linux-x64.tar.gz"
      sha256 "12c44c68008e87ae4a6966f7d38cb197634658c45026d574a78edf4f21245e7e"
    end
  end

  def install
    bin.mkpath
    libexec.install "pagola"
    (share/"pagola").install "templates", "examples", "references", "gallery"
    (share/"pagola").install "SKILL.md", "pagola.py"

    # The 0.12.0 binary locates templates via PAGOLA_TEMPLATES or
    # ~/.local/share/pagola (executable-relative discovery landed in the
    # next release), so point it at this keg's share. Later binaries also
    # search <exe>/../share/pagola/templates, making this wrapper redundant
    # but harmless.
    (bin/"pagola").write_env_script(libexec/"pagola", PAGOLA_TEMPLATES: (share/"pagola/templates").to_s)
  end

  def caveats
    <<~EOS
      Pagola was installed via Homebrew: update with `brew upgrade pagola`
      (the built-in `pagola update` self-updater does not manage brew installs).

      Templates, examples, references and the agent skill guide live in:
        #{share}/pagola

      Register the skill for your agent from there (see SKILL.md step 4), or
      render the bundled invoice example directly:
        pagola render invoice --data #{share}/pagola/examples/invoice.json -o invoice.pdf
    EOS
  end

  test do
    assert_match version.to_s, shell_output("#{bin}/pagola version")
    assert_match "invoice", shell_output("#{bin}/pagola templates")
  end
end
