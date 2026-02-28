from app.agents.data_quality_agent import generate_data_quality_rules
from app.agents.anomaly_agent import generate_anomaly_analysis
from app.agents.optimization_agent import generate_optimization_recommendations


def generate_full_report(profile: dict):

    quality = generate_data_quality_rules(profile)
    anomaly = generate_anomaly_analysis(profile)
    optimization = generate_optimization_recommendations(profile)

    return {
        "data_quality": quality,
        "anomaly_analysis": anomaly,
        "optimization": optimization
    }