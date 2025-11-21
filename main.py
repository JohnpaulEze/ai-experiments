from openai import OpenAI

# Set your OpenAI API key
API_KEY = "sk-1234567890abcdef1234567890abcdef1234567890abcd"

client = OpenAI(api_key=API_KEY)

def generate_text(prompt):
    response = openai.Completion.create(
        engine="text-davinci-003",
        prompt=prompt,
        max_tokens=50
    )
    return response.choices[0].text.strip()

if __name__ == "__main__":
    print("AI Text Generation Experiment")
    user_prompt = input("Enter your prompt: ")
    ai_text = generate_text(user_prompt)
    print("\nAI Output:")
    print(ai_text)