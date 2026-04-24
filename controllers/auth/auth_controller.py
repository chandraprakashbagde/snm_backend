from model.auth.auth_model import AuthModel
from utils.response import success, error
from utils.security import verify_password

class AuthController:

    @staticmethod
    def login(data,path):
        email = data.get("email")
        password = data.get("password")

        # 1. Basic validation
        if not email or not password:
            # return error("Email and password are required", 400)
            return success({
                "email": email
                }, "Email and password are required")

        # 2. Fetch user
        user = AuthModel.get_user_by_email(email)

        # 3. Validation Logic (Security Tip: Use the same message for user-not-found and wrong-pass)
        if not user:
            return error("Invalid email or password", 401)

        if not user.get("is_active"):
            return error("User account is inactive", 403)

        # 4. Password Verification
        if not verify_password(password, user["password_hash"]):
            return error("Invalid email or password", 401)

        # 5. Prepare Response (Creating a clean dict to avoid mutating the original if cached)
        user_data = {
            "id": user["id"],
            "name": user["name"],
            "email": user["email"],
            "role": user["role"]
        }

        return success(user_data, "Login successful")