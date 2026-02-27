from flask import Flask, request, jsonify, render_template
import google.generativeai as genai


genai.configure(api_key=" ")
model = genai.GenerativeModel(model_name="gemini-pro")

response = model.generate_content("Hello, what is insurance?")
print(response.text)

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    question = data.get("question", "")

    try:
        response = model.generate_content(
            [ 
                "You are an insurance assistant.",
                question
            ]
        )
        answer = response.text.strip()
        return jsonify({"answer": answer})
    except Exception as e:
        return jsonify({"answer": f"Error: {str(e)}"})
'''
    try:
        response = model.generate_content(
            model = genai.GenerativeModel(model_name="gemini-pro"),
            messages=[
                {"role": "system", "content": "You are an insurance assistant."},
                {"role": "user", "content": question}
            ]
        )
        answer = response.choices[0].message.content.strip()
        return jsonify({"answer": answer})
    except Exception as e:
        return jsonify({"answer": f"Error: {str(e)}"})
'''

if __name__ == "__main__":
    app.run(debug=True)
