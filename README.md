# YubiLab Frontend v2.0

## AI Agent IDE - Deployed on Render.com

### Quick Start

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Configure environment:
```bash
cp .env.example .env
# Edit .env with your configuration
```

3. Start the server:
```bash
chmod +x start.sh
./start.sh
```

### Render.com Deployment

1. Push this directory to a Git repository
2. Create a new Web Service on Render
3. Set build command: `pip install -r requirements.txt`
4. Set start command: `gunicorn app:app --bind 0.0.0.0:$PORT --worker-class eventlet --workers 1 --timeout 120`
5. Add environment variables from .env

**CRITICAL**: The start command MUST include `--bind 0.0.0.0:$PORT` for Render.com deployment. Render sets the PORT environment variable and expects the app to bind to it.

### Features

- **VS Code Style IDE**: Monaco Editor + xterm.js terminal
- **AI Agent Panel**: Real-time activity feed, streaming, progress tracking
- **Project Upload**: Drag & drop project archives
- **AI Chat**: Direct AI assistance via Groq API
- **File Explorer**: Browse and edit workspace files
- **Authentication**: JWT-based auth with SQLite
- **bKash Payment**: Manual payment verification for Pro plan
- **Admin Panel**: User management and statistics
- **Responsive Design**: Works on desktop and tablet

### Default Admin Credentials

- Username: admin
- Password: yubilab_admin_2024
