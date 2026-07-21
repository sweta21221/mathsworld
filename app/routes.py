from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import (
    login_user,
    logout_user,
    login_required,
    current_user
)

from .forms import (
    RegisterForm,
    LoginForm,
    EditProfileForm,
    ChangePasswordForm
)

from .models import User
from .topics_data import TOPICS
from . import db, bcrypt
from flask import session

main = Blueprint("main", __name__)


# =====================================================
# Helper Function
# =====================================================

def get_topic(topic_name):
    """
    Search every category and return the matching topic.
    """

    for category in TOPICS.values():

        for topic in category:

            # If topic is stored as dictionary
            if isinstance(topic, dict):

                slug = topic["name"].lower().replace(" ", "_")

                if slug == topic_name:
                    return topic

            # If topic is stored as string
            else:

                slug = topic.lower().replace(" ", "_")

                if slug == topic_name:

                    return {
                        "name": topic,
                        "description": f"Learn {topic} step by step.",
                        "formula": "Formula will be added soon.",
                        "example": "Examples will be added soon."
                    }

    return None


# =====================================================
# Home
# =====================================================

@main.route("/")
def home():
    return render_template("index.html")


# =====================================================
# Register
# =====================================================

@main.route("/register", methods=["GET", "POST"])
def register():

    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))

    form = RegisterForm()

    if form.validate_on_submit():

        existing_user = User.query.filter_by(
            email=form.email.data
        ).first()

        if existing_user:

            flash(
                "Email already registered!",
                "danger"
            )

            return render_template(
                "register.html",
                form=form
            )

        hashed_password = bcrypt.generate_password_hash(
            form.password.data
        ).decode("utf-8")

        user = User(

            fullname=form.fullname.data,
            email=form.email.data,
            password=hashed_password,
            college=form.college.data,
            course=form.course.data,
            year=form.year.data

        )

        db.session.add(user)
        db.session.commit()

        flash(
            "Registration Successful! Please Login.",
            "success"
        )

        return redirect(url_for("main.login"))

    return render_template(
        "register.html",
        form=form
    )


# =====================================================
# Login
# =====================================================

@main.route("/login", methods=["GET", "POST"])
def login():

    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))

    form = LoginForm()

    if form.validate_on_submit():

        user = User.query.filter_by(
            email=form.email.data
        ).first()

        if user and bcrypt.check_password_hash(
            user.password,
            form.password.data
        ):

            login_user(
                user,
                remember=form.remember.data
            )

            flash(
                "Login Successful!",
                "success"
            )

            return redirect(
                url_for("main.dashboard")
            )

        flash(
            "Invalid Email or Password!",
            "danger"
        )

    return render_template(
        "login.html",
        form=form
    )


# =====================================================
# Logout
# =====================================================

@main.route("/logout")
@login_required
def logout():

    logout_user()

    flash(
        "Logged out successfully!",
        "success"
    )

    return redirect(
        url_for("main.home")
    )
# =====================================================
# Dashboard
# =====================================================

@main.route("/dashboard")
@login_required
def dashboard():
    return render_template("dashboard.html")


# =====================================================
# Profile
# =====================================================

@main.route("/profile")
@login_required
def profile():
    return render_template("profile.html")


# =====================================================
# Edit Profile
# =====================================================

@main.route("/edit-profile", methods=["GET", "POST"])
@login_required
def edit_profile():

    form = EditProfileForm()

    if request.method == "GET":

        form.fullname.data = current_user.fullname
        form.college.data = current_user.college
        form.course.data = current_user.course
        form.year.data = current_user.year

    if form.validate_on_submit():

        current_user.fullname = form.fullname.data
        current_user.college = form.college.data
        current_user.course = form.course.data
        current_user.year = form.year.data

        db.session.commit()

        flash(
            "Profile Updated Successfully!",
            "success"
        )

        return redirect(
            url_for("main.profile")
        )

    return render_template(
        "edit_profile.html",
        form=form
    )


# =====================================================
# Change Password
# =====================================================

@main.route("/change-password", methods=["GET", "POST"])
@login_required
def change_password():

    form = ChangePasswordForm()

    if form.validate_on_submit():

        if not bcrypt.check_password_hash(
            current_user.password,
            form.current_password.data
        ):

            flash(
                "Current password is incorrect!",
                "danger"
            )

            return redirect(
                url_for("main.change_password")
            )

        current_user.password = bcrypt.generate_password_hash(
            form.new_password.data
        ).decode("utf-8")

        db.session.commit()

        flash(
            "Password Changed Successfully!",
            "success"
        )

        return redirect(
            url_for("main.dashboard")
        )

    return render_template(
        "change_password.html",
        form=form
    )


# =====================================================
# Learn Maths Home
# =====================================================

@main.route("/learn-maths")
@login_required
def learn_maths():

    return render_template(
        "learn_maths.html"
    )


# =====================================================
# Kindergarten
# =====================================================

@main.route("/kg")
@login_required
def kg_topics():

    return render_template(
        "topics_list.html",
        page_title="🧸 Kindergarten Mathematics",
        category="kg",
        topics=TOPICS["kg"]
    )


# =====================================================
# Primary School
# =====================================================

@main.route("/primary")
@login_required
def primary_topics():

    return render_template(
        "topics_list.html",
        page_title="🎈 Primary School Mathematics",
        category="primary",
        topics=TOPICS["primary"]
    )


# =====================================================
# Middle School
# =====================================================

@main.route("/middle")
@login_required
def middle_topics():

    return render_template(
        "topics_list.html",
        page_title="📘 Middle School Mathematics",
        category="middle",
        topics=TOPICS["middle"]
    )


# =====================================================
# High School
# =====================================================

@main.route("/high-school")
@login_required
def high_school_topics():

    return render_template(
        "topics_list.html",
        page_title="🎓 High School Mathematics",
        category="high",
        topics=TOPICS["high"]
    )


# =====================================================
# College
# =====================================================

@main.route("/college")
@login_required
def college_topics():

    return render_template(
        "topics_list.html",
        page_title="🏛 College Mathematics",
        category="college",
        topics=TOPICS["college"]
    )


# =====================================================
# General Pages
# =====================================================

@main.route("/theory")
@login_required
def theory():
    return render_template("theory.html")


@main.route("/practice")
@login_required
def practice():
    return render_template("practice.html")


@main.route("/ai-tutor")
@login_required
def ai_tutor():
    return render_template("ai_tutor.html")
# =====================================================
# Dynamic Topic Detail
# =====================================================

@main.route("/topic/<topic_name>")
@login_required
def maths_topic_detail(topic_name):

    topic = get_topic(topic_name)

    if topic is None:

        flash(
            "Topic not found!",
            "danger"
        )

        return redirect(
            url_for("main.learn_maths")
        )

    return render_template(
        "topic.html",
        topic=topic
    )


# =====================================================
# Legacy Maths Topics Page (Optional)
# =====================================================

@main.route("/maths-topics")
@login_required
def maths_topics():

    return redirect(
        url_for("main.learn_maths")
    )


# =====================================================
# Legacy Topics Page (Optional)
# =====================================================

@main.route("/topics")
@login_required
def topics():

    return redirect(
        url_for("main.learn_maths")
    )


# =====================================================
# Error Pages
# =====================================================

@main.app_errorhandler(404)
def page_not_found(error):

    return render_template(
        "404.html"
    ), 404


@main.app_errorhandler(500)
def internal_server_error(error):

    db.session.rollback()

    return render_template(
        "500.html"
    ), 500


# =====================================================
# COUNTING NUMBERS
# =====================================================

@main.route("/kg/counting-numbers")
@login_required
def counting_numbers():
    return render_template("kg/counting_numbers/index.html")


@main.route("/kg/counting-numbers/theory")
@login_required
def counting_theory():
    return render_template("kg/counting_numbers/theory.html")


@main.route("/kg/counting-numbers/practice")
@login_required
def counting_practice():
    return render_template("kg/counting_numbers/practice.html")


@main.route("/kg/counting-numbers/quiz")
@login_required
def counting_quiz():
    return render_template("kg/counting_numbers/quiz.html")


@main.route("/kg/counting-numbers/games")
@login_required
def counting_games():
    return render_template("kg/counting_numbers/games.html")


@main.route("/kg/counting-numbers/test")
@login_required
def counting_test():
    return render_template("kg/counting_numbers/test.html")


@main.route("/kg/counting-numbers/worksheet")
@login_required
def counting_worksheet():
    return render_template("kg/counting_numbers/worksheet.html")


@main.route("/kg/counting-numbers/ai-tutor")
@login_required
def counting_ai_tutor():
    return render_template("kg/counting_numbers/ai_tutor.html")


@main.route("/kg/counting-numbers/progress")
@login_required
def counting_progress():
    return render_template("kg/counting_numbers/progress.html")


@main.route("/kg/counting-numbers/3d")
@login_required
def counting_3d():
    return render_template("kg/counting_numbers/explanation3d.html")


@main.route("/kg/counting-numbers/upload-work")
@login_required
def counting_upload():
    return render_template("kg/counting_numbers/upload_work.html")

@main.route("/select-buddy/<buddy>")
@login_required
def select_buddy(buddy):

    session["buddy"] = buddy

    return redirect(url_for("main.counting_intro"))


@main.route("/kg/counting-numbers/intro")
@login_required
def counting_intro():

    buddy = session.get("buddy", "robot")

    return render_template(
        "kg/counting_numbers/intro.html",
        buddy=buddy
    )

@main.route("/kg/counting-numbers/number1")
@login_required
def number1():
    return render_template(
        "kg/counting_numbers/number1.html"
    )
