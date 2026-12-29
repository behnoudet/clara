# Clara Desktop (Windows)

Thin [Electron](https://www.electronjs.org/) shell around the official Clara
web app at <https://clara.iphr.qzz.io/app>. It provides a native Windows
window (1200×800), a single-instance lock, and external-link handling
(links outside Clara's origin open in the system browser). All features,
accounts, and data live in the web app — sign in with the `/login` code from
the Telegram bot [@ClaraStudyBot](https://t.me/ClaraStudyBot), exactly as on
the web.

No preload script is needed: the renderer runs with `nodeIntegration: false`,
`contextIsolation: true`, and `sandbox: true`.

## Build

Requirements: Node.js 20+ (Windows recommended for producing the `.exe` files).

```bash
cd desktop
npm install
npm start        # run locally in dev mode
npm run dist     # build Windows installers into desktop/dist/
```

`npm run dist` (electron-builder) produces:

| File | Description |
|---|---|
| `dist/Clara-Setup-<version>.exe` | NSIS installer |
| `dist/Clara-Portable-<version>.exe` | Portable build, no installation |

Configuration lives in `package.json` under `build`:
`appId: io.qzz.iphr.clara.desktop`, `productName: Clara`, icon at
`build/icon.png`.

## CI / Releases

Pushing a `v*` tag (or running the workflow manually) triggers
[`.github/workflows/build-windows.yml`](../.github/workflows/build-windows.yml),
which builds both executables on `windows-latest`, uploads them as workflow
artifacts, and — for tags — attaches them to the GitHub Release.

## License

Proprietary — see [../LICENSE](../LICENSE). This shell is published for
transparency and reproducible builds; Clara's core source code is private.
