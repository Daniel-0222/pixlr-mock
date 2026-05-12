#!/usr/bin/env python3
"""
Standalone script to seed the Pixlr mock database.
Usage: python seed_data.py
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import app, db, _seed_database, User, Project, Template

def main():
    with app.app_context():
        print("Dropping existing tables...")
        db.drop_all()
        print("Creating tables...")
        db.create_all()
        print("Seeding data...")
        _seed_database()

        # Print summary
        users = User.query.all()
        projects = Project.query.all()
        templates = Template.query.all()

        print(f"\nSeeding complete!")
        print(f"  Users: {len(users)}")
        for u in users:
            print(f"    - {u.username} ({u.email}) plan={u.plan}")
        print(f"  Projects: {len(projects)}")
        for p in projects:
            print(f"    - {p.name} ({p.width}x{p.height}) editor={p.editor_type}")
        print(f"  Templates: {len(templates)}")

        categories = {}
        for t in templates:
            key = f"{t.category} > {t.subcategory}"
            categories[key] = categories.get(key, 0) + 1
        for k, v in sorted(categories.items()):
            print(f"    - {k}: {v}")

        print("\nDone! Database is ready.")
        print("\nTest accounts:")
        print("  demo@pixlr.test / demo123 (Premium)")
        print("  test@pixlr.test / test123 (Free)")


if __name__ == "__main__":
    main()
