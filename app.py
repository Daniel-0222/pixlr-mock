import os
import json
import hashlib
import secrets
from datetime import datetime, timedelta
from functools import wraps

from flask import (
    Flask, render_template, request, redirect, url_for,
    flash, session, jsonify, abort
)
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

# ---------------------------------------------------------------------------
# App configuration
# ---------------------------------------------------------------------------
app = Flask(__name__)
app.config["SECRET_KEY"] = secrets.token_hex(32)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///pixlr.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# ---------------------------------------------------------------------------
# Models
# ---------------------------------------------------------------------------

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    display_name = db.Column(db.String(120), default="")
    plan = db.Column(db.String(20), default="free")  # free / plus / premium
    avatar_color = db.Column(db.String(7), default="#6366f1")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    projects = db.relationship("Project", backref="owner", lazy=True)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, default="")
    width = db.Column(db.Integer, default=1080)
    height = db.Column(db.Integer, default=1080)
    editor_type = db.Column(db.String(10), default="x")  # x or e
    thumbnail_color = db.Column(db.String(7), default="#6366f1")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)


class Template(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    category = db.Column(db.String(60), nullable=False)      # Social Media, Marketing, Events
    subcategory = db.Column(db.String(60), nullable=False)    # Instagram Post, Flyer, etc.
    width = db.Column(db.Integer, default=1080)
    height = db.Column(db.Integer, default=1080)
    description = db.Column(db.Text, default="")
    color_primary = db.Column(db.String(7), default="#6366f1")
    color_secondary = db.Column(db.String(7), default="#ec4899")
    tags = db.Column(db.String(500), default="")
    is_premium = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class AIGeneration(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    prompt = db.Column(db.Text, nullable=False)
    style = db.Column(db.String(60), default="realistic")
    width = db.Column(db.Integer, default=512)
    height = db.Column(db.Integer, default=512)
    result_color = db.Column(db.String(7), default="#6366f1")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=True)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if "user_id" not in session:
            flash("Please log in to access this page.", "warning")
            return redirect(url_for("login", next=request.url))
        return f(*args, **kwargs)
    return decorated


def get_current_user():
    if "user_id" in session:
        return db.session.get(User, session["user_id"])
    return None


@app.context_processor
def inject_user():
    return dict(current_user=get_current_user())


# ---------------------------------------------------------------------------
# Routes -- Pages
# ---------------------------------------------------------------------------

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/editor/x/")
def editor_x():
    project_id = request.args.get("project")
    project = None
    if project_id:
        project = db.session.get(Project, int(project_id))
    return render_template("editor_x.html", project=project)


@app.route("/editor/e/")
def editor_e():
    project_id = request.args.get("project")
    project = None
    if project_id:
        project = db.session.get(Project, int(project_id))
    return render_template("editor_e.html", project=project)


@app.route("/remove-background/", methods=["GET", "POST"])
def remove_background():
    result = None
    if request.method == "POST":
        # Simulate processing
        result = {
            "status": "success",
            "message": "Background removed successfully!",
            "original_name": request.form.get("filename", "image.png"),
        }
    return render_template("remove_bg.html", result=result)


@app.route("/ai-image-generator/", methods=["GET", "POST"])
def ai_image_generator():
    generations = []
    if request.method == "POST":
        prompt = request.form.get("prompt", "")
        style = request.form.get("style", "realistic")
        count = int(request.form.get("count", 4))
        width = int(request.form.get("width", 512))
        height = int(request.form.get("height", 512))

        # Generate placeholder results
        colors = ["#6366f1", "#ec4899", "#8b5cf6", "#f59e0b",
                  "#10b981", "#3b82f6", "#ef4444", "#14b8a6"]
        for i in range(min(count, 8)):
            gen = AIGeneration(
                prompt=prompt, style=style,
                width=width, height=height,
                result_color=colors[i % len(colors)],
                user_id=session.get("user_id")
            )
            db.session.add(gen)
            generations.append(gen)
        db.session.commit()

    return render_template("ai_generator.html", generations=generations)


@app.route("/batch-editor/", methods=["GET", "POST"])
def batch_editor():
    results = None
    if request.method == "POST":
        action = request.form.get("action", "resize")
        file_count = int(request.form.get("file_count", 0))
        results = {
            "action": action,
            "processed": file_count,
            "status": "success",
        }
    return render_template("batch_editor.html", results=results)


@app.route("/templates/")
def templates_gallery():
    page = request.args.get("page", 1, type=int)
    per_page = 12
    category = request.args.get("category", "")
    subcategory = request.args.get("subcategory", "")
    search = request.args.get("q", "")

    query = Template.query

    if category:
        query = query.filter_by(category=category)
    if subcategory:
        query = query.filter_by(subcategory=subcategory)
    if search:
        query = query.filter(
            db.or_(
                Template.name.ilike(f"%{search}%"),
                Template.tags.ilike(f"%{search}%"),
                Template.description.ilike(f"%{search}%"),
            )
        )

    pagination = query.order_by(Template.created_at.desc()).paginate(
        page=page, per_page=per_page, error_out=False
    )

    categories = db.session.query(Template.category).distinct().all()
    categories = [c[0] for c in categories]

    subcategories = db.session.query(Template.subcategory).distinct().all()
    subcategories = [s[0] for s in subcategories]

    return render_template(
        "templates_gallery.html",
        templates=pagination.items,
        pagination=pagination,
        categories=categories,
        subcategories=subcategories,
        current_category=category,
        current_subcategory=subcategory,
        search_query=search,
    )


@app.route("/templates/<int:template_id>/")
def template_detail(template_id):
    template = db.session.get(Template, template_id)
    if not template:
        abort(404)
    related = Template.query.filter(
        Template.subcategory == template.subcategory,
        Template.id != template.id
    ).limit(4).all()
    return render_template("template_detail.html", template=template, related=related)


@app.route("/pricing/")
def pricing():
    return render_template("pricing.html")


# ---------------------------------------------------------------------------
# Auth routes
# ---------------------------------------------------------------------------

@app.route("/login/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")

        user = User.query.filter_by(email=email).first()
        if user and user.check_password(password):
            session["user_id"] = user.id
            flash("Welcome back!", "success")
            next_url = request.args.get("next") or url_for("dashboard")
            return redirect(next_url)
        flash("Invalid email or password.", "danger")

    return render_template("login.html")


@app.route("/signup/", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")
        confirm = request.form.get("confirm_password", "")

        errors = []
        if not username or len(username) < 3:
            errors.append("Username must be at least 3 characters.")
        if not email or "@" not in email:
            errors.append("Please enter a valid email.")
        if len(password) < 6:
            errors.append("Password must be at least 6 characters.")
        if password != confirm:
            errors.append("Passwords do not match.")
        if User.query.filter_by(email=email).first():
            errors.append("Email already registered.")
        if User.query.filter_by(username=username).first():
            errors.append("Username already taken.")

        if errors:
            for e in errors:
                flash(e, "danger")
        else:
            user = User(username=username, email=email, display_name=username)
            user.set_password(password)
            colors = ["#6366f1", "#ec4899", "#8b5cf6", "#f59e0b", "#10b981"]
            user.avatar_color = colors[hash(username) % len(colors)]
            db.session.add(user)
            db.session.commit()
            session["user_id"] = user.id
            flash("Account created successfully!", "success")
            return redirect(url_for("dashboard"))

    return render_template("signup.html")


@app.route("/logout/")
def logout():
    session.pop("user_id", None)
    flash("You have been logged out.", "info")
    return redirect(url_for("index"))


# ---------------------------------------------------------------------------
# Dashboard / Account
# ---------------------------------------------------------------------------

@app.route("/dashboard/")
@login_required
def dashboard():
    user = get_current_user()
    projects = Project.query.filter_by(user_id=user.id).order_by(
        Project.updated_at.desc()
    ).all()
    return render_template("dashboard.html", projects=projects)


@app.route("/dashboard/new-project/", methods=["POST"])
@login_required
def new_project():
    user = get_current_user()
    name = request.form.get("name", "Untitled Project")
    width = int(request.form.get("width", 1080))
    height = int(request.form.get("height", 1080))
    editor_type = request.form.get("editor_type", "x")

    colors = ["#6366f1", "#ec4899", "#8b5cf6", "#f59e0b", "#10b981", "#3b82f6"]
    project = Project(
        name=name, width=width, height=height,
        editor_type=editor_type, user_id=user.id,
        thumbnail_color=colors[hash(name) % len(colors)]
    )
    db.session.add(project)
    db.session.commit()

    if editor_type == "e":
        return redirect(url_for("editor_e", project=project.id))
    return redirect(url_for("editor_x", project=project.id))


@app.route("/dashboard/delete-project/<int:project_id>/", methods=["POST"])
@login_required
def delete_project(project_id):
    user = get_current_user()
    project = db.session.get(Project, project_id)
    if project and project.user_id == user.id:
        db.session.delete(project)
        db.session.commit()
        flash("Project deleted.", "info")
    return redirect(url_for("dashboard"))


@app.route("/account/settings/", methods=["GET", "POST"])
@login_required
def account_settings():
    user = get_current_user()
    if request.method == "POST":
        action = request.form.get("action", "profile")
        if action == "profile":
            user.display_name = request.form.get("display_name", user.display_name)
            user.email = request.form.get("email", user.email)
            db.session.commit()
            flash("Profile updated.", "success")
        elif action == "password":
            current = request.form.get("current_password", "")
            new_pw = request.form.get("new_password", "")
            confirm = request.form.get("confirm_password", "")
            if not user.check_password(current):
                flash("Current password is incorrect.", "danger")
            elif len(new_pw) < 6:
                flash("New password must be at least 6 characters.", "danger")
            elif new_pw != confirm:
                flash("New passwords do not match.", "danger")
            else:
                user.set_password(new_pw)
                db.session.commit()
                flash("Password updated.", "success")
        elif action == "plan":
            plan = request.form.get("plan", "free")
            if plan in ("free", "plus", "premium"):
                user.plan = plan
                db.session.commit()
                flash(f"Plan changed to {plan.title()}.", "success")

    return render_template("account_settings.html")


# ---------------------------------------------------------------------------
# API endpoints (for JS interactions)
# ---------------------------------------------------------------------------

@app.route("/api/save-project/", methods=["POST"])
@login_required
def api_save_project():
    data = request.get_json(silent=True) or {}
    user = get_current_user()
    project_id = data.get("project_id")

    if project_id:
        project = db.session.get(Project, int(project_id))
        if project and project.user_id == user.id:
            project.name = data.get("name", project.name)
            project.updated_at = datetime.utcnow()
            db.session.commit()
            return jsonify({"status": "ok", "project_id": project.id})
    else:
        project = Project(
            name=data.get("name", "Untitled"),
            width=data.get("width", 1080),
            height=data.get("height", 1080),
            editor_type=data.get("editor_type", "x"),
            user_id=user.id,
        )
        db.session.add(project)
        db.session.commit()
        return jsonify({"status": "ok", "project_id": project.id})

    return jsonify({"status": "error"}), 400


@app.route("/api/remove-background/", methods=["POST"])
def api_remove_background():
    return jsonify({
        "status": "success",
        "message": "Background removed successfully",
        "processing_time": "2.3s",
    })


@app.route("/api/generate-image/", methods=["POST"])
def api_generate_image():
    data = request.get_json(silent=True) or {}
    prompt = data.get("prompt", "")
    return jsonify({
        "status": "success",
        "prompt": prompt,
        "images": [
            {"id": i, "color": c}
            for i, c in enumerate(["#6366f1", "#ec4899", "#8b5cf6", "#f59e0b"])
        ],
    })


# ---------------------------------------------------------------------------
# Environment support routes (for testing harness)
# ---------------------------------------------------------------------------

@app.route("/env/reset/", methods=["POST", "GET"])
def env_reset():
    """Reset all state: drop tables, recreate, re-seed."""
    db.drop_all()
    db.create_all()
    _seed_database()
    return jsonify({"status": "ok", "message": "Environment reset complete."})


@app.route("/env/state/")
def env_state():
    """Return current database state."""
    users = User.query.all()
    projects = Project.query.all()
    templates = Template.query.all()
    return jsonify({
        "users": [{"id": u.id, "username": u.username, "email": u.email, "plan": u.plan} for u in users],
        "projects": [{"id": p.id, "name": p.name, "user_id": p.user_id, "editor_type": p.editor_type} for p in projects],
        "templates_count": len(templates),
        "logged_in_user": session.get("user_id"),
    })


@app.route("/env/seed/", methods=["POST", "GET"])
def env_seed():
    """Re-seed data without dropping."""
    _seed_database()
    return jsonify({"status": "ok", "message": "Data seeded."})


# ---------------------------------------------------------------------------
# Seed helper (also used by seed_data.py)
# ---------------------------------------------------------------------------

def _seed_database():
    """Populate database with sample data."""

    # --- Users ---
    if not User.query.filter_by(username="demo").first():
        demo = User(username="demo", email="demo@pixlr.test", display_name="Demo User", plan="premium")
        demo.set_password("demo123")
        demo.avatar_color = "#6366f1"
        db.session.add(demo)

    if not User.query.filter_by(username="testuser").first():
        test = User(username="testuser", email="test@pixlr.test", display_name="Test User", plan="free")
        test.set_password("test123")
        test.avatar_color = "#ec4899"
        db.session.add(test)

    db.session.flush()

    demo_user = User.query.filter_by(username="demo").first()
    test_user = User.query.filter_by(username="testuser").first()

    # --- Projects ---
    if Project.query.count() == 0:
        sample_projects = [
            ("Summer Sale Banner", "Banner for summer sale campaign", 1200, 628, "x", demo_user.id, "#f59e0b"),
            ("Product Showcase", "Product photos with effects", 1080, 1080, "e", demo_user.id, "#6366f1"),
            ("Instagram Story", "Story template edit", 1080, 1920, "x", demo_user.id, "#ec4899"),
            ("Logo Design", "Company logo redesign", 800, 800, "e", demo_user.id, "#10b981"),
            ("YouTube Thumbnail", "Video thumbnail design", 1280, 720, "x", demo_user.id, "#8b5cf6"),
            ("Portrait Retouch", "Portrait photo editing", 1200, 1600, "e", test_user.id, "#3b82f6"),
            ("Social Media Post", "Weekly post design", 1080, 1080, "x", test_user.id, "#ef4444"),
        ]
        for name, desc, w, h, etype, uid, color in sample_projects:
            p = Project(
                name=name, description=desc, width=w, height=h,
                editor_type=etype, user_id=uid, thumbnail_color=color,
                created_at=datetime.utcnow() - timedelta(days=hash(name) % 30),
                updated_at=datetime.utcnow() - timedelta(days=hash(name) % 10),
            )
            db.session.add(p)

    # --- Templates ---
    if Template.query.count() == 0:
        template_data = _get_template_data()
        for t in template_data:
            tmpl = Template(**t)
            db.session.add(tmpl)

    db.session.commit()


def _get_template_data():
    """Return list of template dicts for seeding."""
    templates = []

    # --- Social Media ---
    sm_templates = [
        # Instagram Post
        ("Minimalist Quote Post", "Instagram Post", 1080, 1080, "Clean quote design with gradient background", "#6366f1", "#ec4899", "quote,minimal,gradient,instagram"),
        ("Product Feature Post", "Instagram Post", 1080, 1080, "Showcase your product with style", "#f59e0b", "#ef4444", "product,feature,showcase,instagram"),
        ("Sale Announcement", "Instagram Post", 1080, 1080, "Bold sale announcement template", "#ef4444", "#f59e0b", "sale,discount,announcement,instagram"),
        ("Motivational Post", "Instagram Post", 1080, 1080, "Inspiring motivational design", "#10b981", "#3b82f6", "motivation,inspire,quote,instagram"),
        ("Photo Collage", "Instagram Post", 1080, 1080, "Multi-photo collage layout", "#8b5cf6", "#ec4899", "collage,photo,grid,instagram"),
        ("Food Photography", "Instagram Post", 1080, 1080, "Restaurant menu style post", "#f59e0b", "#10b981", "food,restaurant,menu,instagram"),
        # Instagram Story
        ("Story Poll Template", "Instagram Story", 1080, 1920, "Interactive poll story design", "#ec4899", "#8b5cf6", "poll,interactive,story,instagram"),
        ("Behind the Scenes", "Instagram Story", 1080, 1920, "BTS story template", "#6366f1", "#3b82f6", "bts,behind,scenes,story"),
        ("New Arrival Story", "Instagram Story", 1080, 1920, "Product launch story", "#f59e0b", "#ef4444", "new,arrival,launch,story"),
        ("Countdown Story", "Instagram Story", 1080, 1920, "Event countdown design", "#ef4444", "#ec4899", "countdown,event,timer,story"),
        ("Q&A Story", "Instagram Story", 1080, 1920, "Question and answer template", "#10b981", "#6366f1", "qa,question,answer,story"),
        # Facebook Cover
        ("Business Cover Photo", "Facebook Cover", 820, 312, "Professional business cover", "#3b82f6", "#6366f1", "business,professional,cover,facebook"),
        ("Event Cover Photo", "Facebook Cover", 820, 312, "Event promotion cover", "#ec4899", "#8b5cf6", "event,promotion,cover,facebook"),
        ("Seasonal Cover", "Facebook Cover", 820, 312, "Seasonal themed cover photo", "#10b981", "#f59e0b", "seasonal,holiday,cover,facebook"),
        ("Personal Brand Cover", "Facebook Cover", 820, 312, "Personal branding cover", "#6366f1", "#ec4899", "personal,brand,cover,facebook"),
        ("Community Cover", "Facebook Cover", 820, 312, "Community group cover photo", "#8b5cf6", "#3b82f6", "community,group,cover,facebook"),
        # YouTube Thumbnail
        ("Gaming Thumbnail", "YouTube Thumbnail", 1280, 720, "Gaming video thumbnail", "#ef4444", "#f59e0b", "gaming,video,thumbnail,youtube"),
        ("Tutorial Thumbnail", "YouTube Thumbnail", 1280, 720, "How-to tutorial thumbnail", "#3b82f6", "#10b981", "tutorial,howto,thumbnail,youtube"),
        ("Vlog Thumbnail", "YouTube Thumbnail", 1280, 720, "Vlog style thumbnail", "#ec4899", "#6366f1", "vlog,lifestyle,thumbnail,youtube"),
        ("Review Thumbnail", "YouTube Thumbnail", 1280, 720, "Product review thumbnail", "#f59e0b", "#ef4444", "review,product,thumbnail,youtube"),
        ("Podcast Thumbnail", "YouTube Thumbnail", 1280, 720, "Podcast episode thumbnail", "#8b5cf6", "#ec4899", "podcast,episode,thumbnail,youtube"),
    ]
    for name, sub, w, h, desc, c1, c2, tags in sm_templates:
        templates.append({
            "name": name, "category": "Social Media", "subcategory": sub,
            "width": w, "height": h, "description": desc,
            "color_primary": c1, "color_secondary": c2, "tags": tags,
            "is_premium": "collage" in tags or "podcast" in tags,
        })

    # --- Marketing ---
    mk_templates = [
        # Flyer
        ("Business Flyer", "Flyer", 2480, 3508, "Professional business flyer", "#3b82f6", "#6366f1", "business,corporate,flyer"),
        ("Event Flyer", "Flyer", 2480, 3508, "Event promotion flyer", "#ec4899", "#8b5cf6", "event,party,flyer"),
        ("Sale Flyer", "Flyer", 2480, 3508, "Clearance sale flyer", "#ef4444", "#f59e0b", "sale,clearance,discount,flyer"),
        ("Restaurant Flyer", "Flyer", 2480, 3508, "Restaurant menu flyer", "#f59e0b", "#10b981", "restaurant,food,menu,flyer"),
        ("Fitness Flyer", "Flyer", 2480, 3508, "Gym and fitness flyer", "#10b981", "#3b82f6", "fitness,gym,health,flyer"),
        # Poster
        ("Movie Poster", "Poster", 2400, 3600, "Cinema style movie poster", "#1a1a2e", "#ef4444", "movie,cinema,film,poster"),
        ("Concert Poster", "Poster", 2400, 3600, "Music concert poster", "#8b5cf6", "#ec4899", "concert,music,live,poster"),
        ("Conference Poster", "Poster", 2400, 3600, "Professional conference poster", "#3b82f6", "#6366f1", "conference,professional,poster"),
        ("Art Exhibition Poster", "Poster", 2400, 3600, "Gallery exhibition poster", "#6366f1", "#10b981", "art,gallery,exhibition,poster"),
        ("Motivational Poster", "Poster", 2400, 3600, "Inspirational quote poster", "#f59e0b", "#ec4899", "motivation,quote,inspiration,poster"),
        # Business Card
        ("Modern Business Card", "Business Card", 1050, 600, "Clean modern design", "#6366f1", "#ec4899", "modern,clean,business,card"),
        ("Creative Business Card", "Business Card", 1050, 600, "Creative artistic design", "#ec4899", "#f59e0b", "creative,artistic,business,card"),
        ("Minimal Business Card", "Business Card", 1050, 600, "Minimalist design", "#1a1a2e", "#6366f1", "minimal,simple,business,card"),
        ("Corporate Business Card", "Business Card", 1050, 600, "Corporate professional card", "#3b82f6", "#1a1a2e", "corporate,professional,business,card"),
        ("Elegant Business Card", "Business Card", 1050, 600, "Elegant premium design", "#f59e0b", "#8b5cf6", "elegant,premium,business,card"),
        # Brochure
        ("Company Brochure", "Brochure", 2480, 3508, "Company profile brochure", "#3b82f6", "#6366f1", "company,profile,brochure"),
        ("Product Brochure", "Brochure", 2480, 3508, "Product catalog brochure", "#10b981", "#f59e0b", "product,catalog,brochure"),
        ("Travel Brochure", "Brochure", 2480, 3508, "Travel agency brochure", "#ec4899", "#3b82f6", "travel,tourism,brochure"),
        ("Real Estate Brochure", "Brochure", 2480, 3508, "Property listing brochure", "#6366f1", "#10b981", "realestate,property,brochure"),
        ("Healthcare Brochure", "Brochure", 2480, 3508, "Medical services brochure", "#3b82f6", "#10b981", "healthcare,medical,brochure"),
    ]
    for name, sub, w, h, desc, c1, c2, tags in mk_templates:
        templates.append({
            "name": name, "category": "Marketing", "subcategory": sub,
            "width": w, "height": h, "description": desc,
            "color_primary": c1, "color_secondary": c2, "tags": tags,
            "is_premium": "elegant" in tags or "travel" in tags,
        })

    # --- Events ---
    ev_templates = [
        # Invitation
        ("Formal Invitation", "Invitation", 1200, 1800, "Formal event invitation", "#6366f1", "#f59e0b", "formal,elegant,invitation"),
        ("Party Invitation", "Invitation", 1200, 1800, "Fun party invitation", "#ec4899", "#f59e0b", "party,fun,celebration,invitation"),
        ("Dinner Invitation", "Invitation", 1200, 1800, "Dinner event invitation", "#8b5cf6", "#6366f1", "dinner,gala,invitation"),
        ("Baby Shower Invitation", "Invitation", 1200, 1800, "Baby shower invite", "#ec4899", "#10b981", "baby,shower,invitation"),
        ("Graduation Invitation", "Invitation", 1200, 1800, "Graduation ceremony invite", "#3b82f6", "#f59e0b", "graduation,ceremony,invitation"),
        # Birthday
        ("Kids Birthday", "Birthday", 1200, 1800, "Fun kids birthday card", "#f59e0b", "#ec4899", "kids,birthday,fun,colorful"),
        ("Elegant Birthday", "Birthday", 1200, 1800, "Elegant birthday invitation", "#6366f1", "#8b5cf6", "elegant,birthday,classy"),
        ("Milestone Birthday", "Birthday", 1200, 1800, "Milestone celebration card", "#ef4444", "#f59e0b", "milestone,birthday,celebration"),
        ("Photo Birthday Card", "Birthday", 1200, 1800, "Photo birthday card", "#10b981", "#3b82f6", "photo,birthday,personal"),
        ("Surprise Party", "Birthday", 1200, 1800, "Surprise party invitation", "#ec4899", "#6366f1", "surprise,party,birthday"),
        # Wedding
        ("Classic Wedding", "Wedding", 1200, 1800, "Classic elegant wedding invite", "#f59e0b", "#6366f1", "classic,elegant,wedding"),
        ("Modern Wedding", "Wedding", 1200, 1800, "Modern minimalist wedding", "#6366f1", "#ec4899", "modern,minimal,wedding"),
        ("Floral Wedding", "Wedding", 1200, 1800, "Floral themed wedding invite", "#ec4899", "#10b981", "floral,garden,wedding"),
        ("Rustic Wedding", "Wedding", 1200, 1800, "Rustic country style wedding", "#f59e0b", "#8b5cf6", "rustic,country,wedding"),
        ("Beach Wedding", "Wedding", 1200, 1800, "Beach destination wedding invite", "#3b82f6", "#f59e0b", "beach,destination,wedding"),
    ]
    for name, sub, w, h, desc, c1, c2, tags in ev_templates:
        templates.append({
            "name": name, "category": "Events", "subcategory": sub,
            "width": w, "height": h, "description": desc,
            "color_primary": c1, "color_secondary": c2, "tags": tags,
            "is_premium": "elegant" in tags or "destination" in tags,
        })

    return templates


# ---------------------------------------------------------------------------
# Initialise DB on first run
# ---------------------------------------------------------------------------

with app.app_context():
    db.create_all()
    _seed_database()


# ---------------------------------------------------------------------------
# Run
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
