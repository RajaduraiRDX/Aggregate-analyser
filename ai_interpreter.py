from groq import Groq
import os

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def interpret(features):

    prompt = f"""
You are a Civil Engineering Materials Expert.

Interpret these aggregate characteristics:

Texture Index: {features['texture']}
Roughness Index: {features['roughness']}
Circularity: {features['circularity']}
Aspect Ratio: {features['aspect_ratio']}
Feret Diameter: {features['feret']}

Predict:

1. Surface Texture
2. Particle Shape
3. Aggregate-Mortar Bond Strength
4. Aggregate-Bitumen Adhesion
5. Mechanical Interlocking
6. Recommended Applications
7. Overall Engineering Assessment

Return a professional report.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role":"user",
                "content":prompt
            }
        ]
    )

    return response.choices[0].message.content
