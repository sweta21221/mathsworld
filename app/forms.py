from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, BooleanField
from wtforms.validators import DataRequired, Email, EqualTo, Length


# =========================
# Register Form
# =========================
class RegisterForm(FlaskForm):

    fullname = StringField(
        "Full Name",
        validators=[DataRequired(), Length(min=3, max=100)]
    )

    email = StringField(
        "Email",
        validators=[DataRequired(), Email()]
    )

    password = PasswordField(
        "Password",
        validators=[DataRequired(), Length(min=6)]
    )

    confirm_password = PasswordField(
        "Confirm Password",
        validators=[
            DataRequired(),
            EqualTo("password", message="Passwords must match")
        ]
    )

    college = StringField("College")

    course = StringField("Course")

    year = StringField("Year")

    submit = SubmitField("Register")


# =========================
# Login Form
# =========================
class LoginForm(FlaskForm):

    email = StringField(
        "Email",
        validators=[DataRequired(), Email()]
    )

    password = PasswordField(
        "Password",
        validators=[DataRequired()]
    )

    remember = BooleanField("Remember Me")

    submit = SubmitField("Login")


# =========================
# Edit Profile Form
# =========================
class EditProfileForm(FlaskForm):

    fullname = StringField(
        "Full Name",
        validators=[DataRequired(), Length(min=3, max=100)]
    )

    college = StringField(
        "College",
        validators=[DataRequired()]
    )

    course = StringField(
        "Course",
        validators=[DataRequired()]
    )

    year = StringField(
        "Year",
        validators=[DataRequired()]
    )

    submit = SubmitField("Update Profile")


# =========================
# Change Password Form
# =========================
class ChangePasswordForm(FlaskForm):

    current_password = PasswordField(
        "Current Password",
        validators=[DataRequired()]
    )

    new_password = PasswordField(
        "New Password",
        validators=[
            DataRequired(),
            Length(min=6)
        ]
    )

    confirm_password = PasswordField(
        "Confirm New Password",
        validators=[
            DataRequired(),
            EqualTo(
                "new_password",
                message="Passwords must match"
            )
        ]
    )

    submit = SubmitField("Change Password")