import time

def analyze_ingredients_logic(ingredients_text, user_profile):
    """
    Simulates AI analysis of ingredients based on user profile.
    Returns: PlainSpeak translation, Gut Twin reaction, and Detailed Reasoning.
    """
    
    # Mock "AI" Delay for realism
    time.sleep(1.5) 
    
    ingredients_lower = ingredients_text.lower()
    profile_name = user_profile.get("name", "User")
    sensitivities = user_profile.get("sensitivities", [])
    
    # Default Response
    response = {
        "plain_speak": [],
        "twin_reaction": "neutral", # happy, neutral, bloated, sluggish
        "twin_message": f"{profile_name}, this looks okay, but check the details.",
        "verdict_title": "Moderation Needed",
        "verdict_color": "yellow"
    }

    # "Reasoning" Logic (Rule-based Mock)
    
    # 1. Sugar Check
    if "sugar" in ingredients_lower or "syrup" in ingredients_lower or "maltodextrin" in ingredients_lower:
        if "sugar_sensitive" in sensitivities or "avoid_sugar" in sensitivities:
            response["twin_reaction"] = "sluggish"
            response["twin_message"] = "Ugh, this will make me crash in an hour."
            response["verdict_title"] = "Energy Crash Warning"
            response["verdict_color"] = "red"
            
            response["plain_speak"].append({
                "original": "High Fructose Corn Syrup / Sugar",
                "translated": "Fast-Acting Energy Spike (and Crash)",
                "impact": "negative"
            })
        else:
            response["plain_speak"].append({
                "original": "Sugar",
                "translated": "Sweet Energy",
                "impact": "neutral"
            })

    # 2. Sodium/Salt Check
    if "salt" in ingredients_lower or "sodium" in ingredients_lower:
        if "bloating" in sensitivities:
            response["twin_reaction"] = "bloated"
            response["twin_message"] = "I'm feeling puffy just looking at this."
            response["verdict_title"] = "Bloat Alert"
            response["verdict_color"] = "orange"
             
            response["plain_speak"].append({
                "original": "Sodium",
                "translated": "Water Retention Agent",
                "impact": "negative"
            })

    # 3. Palm Oil / Processed Check
    if "palm oil" in ingredients_lower:
         response["plain_speak"].append({
                "original": "Palm Oil",
                "translated": "Highly Processed Fat",
                "impact": "negative"
            })

    # 4. Safe / Healthy Check (if no negatives found yet)
    if not response["plain_speak"] and "water" in ingredients_lower:
         response["twin_reaction"] = "happy"
         response["twin_message"] = "Finally, something clean!"
         response["verdict_title"] = "Clean Choice"
         response["verdict_color"] = "green"

    # Fallback if empty
    if not response["plain_speak"]:
        response["plain_speak"].append({
            "original": "Ingredients",
            "translated": "Standard stuff, nothing scary stands out.",
            "impact": "neutral"
        })
        
    return response
