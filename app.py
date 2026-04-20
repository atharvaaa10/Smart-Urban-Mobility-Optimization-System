from flask import Flask, jsonify, render_template
from flask_cors import CORS
from werkzeug.exceptions import HTTPException
from config import Config

def create_app(config_class=Config):
    # Initialize app
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Enable CORS
    CORS(app)

    # JSON error handling
    @app.errorhandler(Exception)
    def handle_exception(e):
        # Pass through HTTP errors
        if isinstance(e, HTTPException):
            return jsonify({
                "error": e.name,
                "message": e.description,
                "status": e.code
            }), e.code
        
        # Log the actual error for the developer
        app.logger.error(f"Unhandled Exception: {str(e)}")
        
        # Handle non-HTTP errors
        return jsonify({
            "error": "Internal Server Error",
            "message": "An unexpected error occurred during algorithm execution. Check your input format.",
            "status": 500,
            "details": str(e) if app.config.get("DEBUG") else None
        }), 500

    # Root route — serve the frontend dashboard
    @app.route("/")
    def index():
        return render_template("index.html")

    # Register actual implementation for Phase 2
    from modules.divide_conquer.routes import divide_conquer_bp
    app.register_blueprint(divide_conquer_bp, url_prefix='/api/divide-conquer')

    # Phase 3: Greedy module (real implementation)
    from modules.greedy.routes import greedy_bp
    app.register_blueprint(greedy_bp, url_prefix='/api/greedy')

    # Phase 4: Dynamic Programming module (real implementation)
    from modules.dynamic_programming.routes import dp_bp
    app.register_blueprint(dp_bp, url_prefix='/api/dp')

    # Phase 5: Graph Algorithms module (real implementation)
    from modules.graph.routes import graph_bp
    app.register_blueprint(graph_bp, url_prefix='/api/graph')

    # Phase 6: Backtracking and Branch & Bound module
    from modules.backtracking.routes import backtracking_bp
    app.register_blueprint(backtracking_bp, url_prefix='/api/backtracking')

    # Phase 7: Algorithm Analysis module
    from modules.analysis.routes import analysis_bp
    app.register_blueprint(analysis_bp, url_prefix='/api/analysis')

    # Phase 9: City Simulation module
    from modules.simulation.routes import simulation_bp
    app.register_blueprint(simulation_bp, url_prefix='/api/simulation')

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(host=app.config["HOST"], port=app.config["PORT"], debug=app.config["DEBUG"])
