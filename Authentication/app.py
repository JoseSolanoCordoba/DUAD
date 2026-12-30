from flask import Flask, request, jsonify

from user_repository import user_repository
from fruit_repository import fruit_repository
from invoice_repository import invoice_repository
from jwt_manager import JWTManager

from cryptography.hazmat.primitives.asymmetric import rsa


ACCESS_TOKEN_EXPIRATION = 60 * 15  
REFRESH_TOKEN_EXPIRATION = 60 * 60 * 24 * 7  

app = Flask("user-service")

private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

public_key = private_key.public_key()

jwt_manager = JWTManager(
    private_key=private_key,
    public_key=public_key,
    algorithm="RS256",
    access_expiration=ACCESS_TOKEN_EXPIRATION,
    refresh_expiration=REFRESH_TOKEN_EXPIRATION,
)

@app.route("/liveness")
def liveness():
    return jsonify(message="Service is running")

@app.route("/register", methods=["POST"])
def register():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")

    if username is None or password is None:
        return jsonify(error="Username and password are required"), 400

    new_user = user_repository.create(username, password)
    access_token, refresh_token = jwt_manager.generate_tokens(new_user.id)

    return jsonify(access_token=access_token, refresh_token=refresh_token), 201

@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")

    if username is None or password is None:
        return jsonify(error="Username and password are required"), 400

    user = user_repository.get_by_credentials(username, password)
    if user is None:
        return jsonify(error="Invalid username or password"), 401

    access_token, refresh_token = jwt_manager.generate_tokens(user.id)
    return jsonify(access_token=access_token, refresh_token=refresh_token)

@app.route("/me")
def me():
    token = request.headers.get("Authorization")
    if token is None:
        return jsonify(error="Missing Authorization header"), 401

    token = token.replace("Bearer ", "")
    decoded = jwt_manager.decode_token(token, "access")
    if decoded is None:
        return jsonify(error="Invalid or expired access token"), 401

    user = user_repository.get_by_id(decoded["id"])
    if user is None:
        return jsonify(error="User not found"), 404

    return jsonify(id=user.id, username=user.username)

@app.route("/refresh", methods=["POST"])
def refresh():
    data = request.get_json()
    refresh_token = data.get("refresh_token")

    if refresh_token is None:
        return jsonify(error="Refresh token is required"), 400

    decoded = jwt_manager.decode_token(refresh_token, "refresh")
    if decoded is None:
        return jsonify(error="Invalid or expired refresh token"), 401

    user = user_repository.get_by_id(decoded["id"])
    if user is None:
        return jsonify(error="User not found"), 404

    access_token, new_refresh_token = jwt_manager.generate_tokens(user.id)
    return jsonify(access_token=access_token, refresh_token=new_refresh_token)

@app.route("/add_fruit", methods=["POST"])
def add_fruit():
    data = request.get_json()
    fruit_name = data.get("fruit_name")
    price = data.get("price")
    quantity = data.get("quantity")

    if fruit_name is None or price is None or quantity is None:
        return jsonify(error="Fruit name, price and quantity are required"), 400

    new_fruit = fruit_repository.create(fruit_name, price, quantity)

    return jsonify(new_fruit), 201

@app.route("/get_fruit", methods=["POST"])
def get_fruit():
    data = request.get_json()
    fruit_name = data.get("fruit_name")
    fruit_id = data.get("price")

    if fruit_name is None and fruit_id is None:
        return jsonify(error="At least one identification is needed"), 400
    
    if fruit_name:
        fruit_info = fruit_repository.get_by_fruit_name(fruit_name)
    if fruit_id:
        fruit_info = fruit_repository.get_by_id(fruit_id)

    return jsonify(fruit_info), 201

@app.route("/buy", methods=["POST"])
def buy():
    data = request.get_json()
    user_id = data.get("user_id")
    products = data.get("products")
    amount = 0

    if products is None:
        return jsonify(error="At least one product must be bought"), 400
    
    for product in products:
        fruit_id = int(product.get("fruit_id"))
        fruit_quantity = int(product.get("quantity"))

        fruit_repository.decrease_quantity(int(fruit_id), int(fruit_quantity))
        fruit_price = fruit_repository.get_by_id(fruit_id).price
        amount = amount + fruit_price*fruit_quantity
    invoice_repository.create(user_id, amount)

    return jsonify(), 201



if __name__ == "__main__":
    app.run(debug=True)