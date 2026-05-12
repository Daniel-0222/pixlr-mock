# Pixlr Mock Site

A comprehensive mock website simulating [pixlr.com](https://pixlr.com), built for browser agent testing, GUI agent evaluation, and web automation research.

## What This Project Does

This project provides a **fully functional, local mock** of the Pixlr photo editing platform. It replicates the core pages, navigation flows, user interactions, and visual design of pixlr.com without connecting to any external services. All data is stored in a local SQLite database and can be reset on demand.

The mock is designed for:
- **Browser agent / GUI agent training and evaluation** - provides realistic web interactions across multiple page types
- **Web automation testing** - standard HTML forms, navigation, state management, and CRUD operations
- **Playwright / Selenium test development** - deterministic, resettable environment

## Pages & Features Implemented

### Core Pages (14 pages)
| Page | Route | Description |
|------|-------|-------------|
| Homepage | `/` | Hero section, product cards, feature grid, CTA |
| Pixlr X Editor | `/editor/x/` | Simple photo editor with tool sidebar, canvas, properties/filters/adjustments panel |
| Pixlr E Editor | `/editor/e/` | Advanced editor with layers panel, navigator, history, blend modes, opacity controls |
| Remove Background | `/remove-background/` | AI background removal with upload dropzone, processing simulation, result comparison |
| AI Image Generator | `/ai-image-generator/` | Text-to-image form with style presets, prompt suggestions, result grid |
| Batch Editor | `/batch-editor/` | Multi-image processing with action selection (resize, crop, convert, filter, watermark) |
| Templates Gallery | `/templates/` | 56 templates with search, category/subcategory filtering, pagination (12/page), sort |
| Template Detail | `/templates/<id>/` | Single template view with metadata, tags, related templates |
| Pricing | `/pricing/` | 3-tier pricing (Free/Plus/Premium), monthly/yearly toggle, feature comparison table, FAQ |
| Login | `/login/` | Email/password form, social auth buttons (Google/Facebook), remember me |
| Signup | `/signup/` | Registration with validation, password strength indicator |
| Dashboard | `/dashboard/` | User projects grid, quick action cards, new project creation |
| Account Settings | `/account/settings/` | Profile editing, password change, plan management, notification preferences |
| Logout | `/logout/` | Session termination |

### Functional Features
- **Authentication**: Full login/signup/logout flow with session management
- **Project CRUD**: Create, view, delete projects from dashboard; open in editor
- **Template Search**: Full-text search across name, description, and tags
- **Category Filtering**: Filter by category (Social Media, Marketing, Events) and subcategory (Instagram Post, YouTube Thumbnail, Wedding, etc.)
- **Pagination**: 12 items per page with page navigation
- **Flash Messages**: Success/error/warning/info notifications
- **Responsive Design**: Works on desktop, tablet, and mobile viewports
- **Dark Theme**: Consistent dark UI matching pixlr.com's aesthetic

### Environment Support Routes (for test harness)
| Route | Method | Description |
|-------|--------|-------------|
| `/env/reset/` | GET/POST | Drop all tables, recreate, re-seed data |
| `/env/state/` | GET | Return current database state as JSON |
| `/env/seed/` | GET/POST | Re-seed data without dropping |

### API Endpoints
| Route | Method | Description |
|-------|--------|-------------|
| `/api/save-project/` | POST | Save/create project (JSON) |
| `/api/remove-background/` | POST | Simulate background removal |
| `/api/generate-image/` | POST | Simulate image generation |

## Seed Data
- **2 users**: `demo@pixlr.test` / `demo123` (Premium plan), `test@pixlr.test` / `test123` (Free plan)
- **7 sample projects** across both users
- **56 templates** across 3 categories and 13 subcategories:
  - Social Media: Instagram Post (6), Instagram Story (5), Facebook Cover (5), YouTube Thumbnail (5)
  - Marketing: Flyer (5), Poster (5), Business Card (5), Brochure (5)
  - Events: Invitation (5), Birthday (5), Wedding (5)

## Tech Stack
- **Backend**: Flask 3.0, Flask-SQLAlchemy, Flask-Login
- **Database**: SQLite (local, resettable)
- **Frontend**: Vanilla HTML/CSS/JS, Inter font (Google Fonts)
- **Styling**: CSS custom properties, dark theme (#1a1a2e base), gradient accents (#6366f1 to #ec4899)

## Setup & Running

```bash
# Install dependencies
pip install -r requirements.txt

# Run the server (seeds database automatically on first run)
python app.py

# Access at http://localhost:5000
```

## Quality Achieved

### Visual Fidelity
- Dark theme matching pixlr.com's color scheme (dark navy background, purple-pink gradient accents)
- Fixed navigation bar with dropdown menus, avatar button for logged-in users
- Gradient buttons, rounded cards, subtle borders and shadows
- SVG logo and icons throughout
- Responsive layout across all breakpoints (desktop/tablet/mobile)

### Functional Completeness
- **14 distinct pages** covering all major sections of pixlr.com
- **Full CRUD operations** for user accounts and projects
- **Search, filter, and pagination** on template gallery
- **Simulated editor interfaces** with tool selection, canvas area, and property panels
- **Both editors** (simple X and advanced E with layers) implemented
- **All 5 product tools** represented: Pixlr X, Pixlr E, Remove Background, AI Image Generator, Batch Editor
- **Authentication flow** with proper session management, validation, and error handling
- **3-tier pricing page** with comparison table and FAQ

### Testing Infrastructure
- Environment reset/seed routes for deterministic state
- JSON state inspection endpoint
- API endpoints for programmatic interaction
- All routes return 200 status codes
- Template search works with partial matching across multiple fields

### Code Quality
- ~3,500 lines across 20 files (14 templates, 3 JS files, 1 CSS file, Python app + seed)
- Clean separation: routes, models, templates, static assets
- CSS custom properties for consistent theming
- Jinja2 template inheritance with proper block structure

## File Structure

```
pixlr-mock/
├── app.py                  # Flask app with all routes, models, and seed logic
├── requirements.txt        # Python dependencies
├── seed_data.py           # Standalone seed script
├── templates/
│   ├── base.html          # Base layout (nav, footer, flash messages)
│   ├── index.html         # Homepage
│   ├── editor_x.html      # Pixlr X simple editor
│   ├── editor_e.html      # Pixlr E advanced editor
│   ├── remove_bg.html     # Background remover
│   ├── ai_generator.html  # AI image generator
│   ├── batch_editor.html  # Batch editor
│   ├── templates_gallery.html  # Template browsing
│   ├── template_detail.html    # Single template view
│   ├── pricing.html       # Pricing plans
│   ├── login.html         # Login page
│   ├── signup.html        # Registration page
│   ├── dashboard.html     # User dashboard
│   └── account_settings.html  # Account settings
└── static/
    ├── css/
    │   └── style.css      # Main stylesheet (~2,500 lines)
    └── js/
        ├── main.js        # Global interactions (nav, dropdowns, flash)
        └── editor.js      # Editor simulation logic
```
