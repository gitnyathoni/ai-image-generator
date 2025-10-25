import openai
class PromptEnhancer:
    def enhance(self, raw_prompt):
        resp = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[{"role":"user","content":f"Enhance this image prompt for Stable Diffusion: {raw_prompt}"}]
        )
        return resp.choices[0].message.content
