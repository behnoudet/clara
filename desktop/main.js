// Clara — Windows desktop shell (Electron thin wrapper around the official web app).
// The app itself lives at https://clara.iphr.qzz.io/app ; this shell only
// provides a native window, single-instance behaviour, and external-link handling.

const { app, BrowserWindow, Menu, shell } = require('electron');

const APP_URL = 'https://clara.iphr.qzz.io/app';
const APP_ORIGIN = new URL(APP_URL).origin;

// Single instance: focus the existing window instead of opening a second copy.
if (!app.requestSingleInstanceLock()) {
  app.quit();
} else {
  let mainWindow = null;

  function createWindow() {
    mainWindow = new BrowserWindow({
      width: 1200,
      height: 800,
      minWidth: 420,
      minHeight: 600,
      title: 'Clara',
      backgroundColor: '#050807',
      autoHideMenuBar: true,
      show: false,
      webPreferences: {
        nodeIntegration: false,
        contextIsolation: true,
        sandbox: true,
      },
    });

    // No application menu — Clara's own UI is the interface.
    Menu.setApplicationMenu(null);

    mainWindow.once('ready-to-show', () => mainWindow.show());

    // Keep the window title as "Clara" regardless of page title changes.
    mainWindow.on('page-title-updated', (event) => event.preventDefault());

    // External links (target=_blank / window.open) go to the system browser.
    mainWindow.webContents.setWindowOpenHandler(({ url }) => {
      if (url.startsWith('http://') || url.startsWith('https://')) {
        shell.openExternal(url);
      }
      return { action: 'deny' };
    });

    // In-page navigation away from Clara's origin also goes external,
    // so the shell never turns into a generic browser.
    mainWindow.webContents.on('will-navigate', (event, url) => {
      try {
        if (new URL(url).origin !== APP_ORIGIN) {
          event.preventDefault();
          shell.openExternal(url);
        }
      } catch {
        event.preventDefault();
      }
    });

    mainWindow.on('closed', () => {
      mainWindow = null;
    });

    mainWindow.loadURL(APP_URL);
  }

  app.on('second-instance', () => {
    if (mainWindow) {
      if (mainWindow.isMinimized()) mainWindow.restore();
      mainWindow.focus();
    }
  });

  app.whenReady().then(() => {
    createWindow();
    app.on('activate', () => {
      if (BrowserWindow.getAllWindows().length === 0) createWindow();
    });
  });

  app.on('window-all-closed', () => {
    if (process.platform !== 'darwin') app.quit();
  });
}
