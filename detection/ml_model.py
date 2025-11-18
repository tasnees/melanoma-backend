import random

def predict_skin(image_file):
    """
    Simulate melanoma detection
    Later you'll replace this with your real AI model
    """
    # Simulate different results
    confidence = round(random.uniform(0.70, 0.98), 3)
    
    if confidence > 0.85:
        prediction = "melanoma"
        risk_level = "HIGH"
        recommendation = "🔴 URGENT: Please consult a dermatologist immediately"
    elif confidence > 0.75:
        prediction = "suspicious" 
        risk_level = "MEDIUM"
        recommendation = "🟡 CAUTION: Schedule a dermatology appointment soon"
    else:
        prediction = "benign"
        risk_level = "LOW" 
        recommendation = "🟢 LOW RISK: Continue regular skin checks"
    
    return {
        "prediction": prediction,
        "confidence": confidence,
        "risk_level": risk_level,
        "recommendation": recommendation,
        "note": "⚠️ This is a simulation. Always consult doctors for real diagnosis."
    }