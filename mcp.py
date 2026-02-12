import requests

class MCPClient:
    url = "http://localhost:11434/api/generate"
    def generate(self,  prompt):
        data = {
            "model": "llama3.1",
            "prompt": prompt,
            "stream": False
        }
        response = requests.post(self.url, json=data)
        
        if(response.status_code != 200):
            print(f"Error: {response.status_code} - {response.text}")
            return None
        
        return response.json()['response']