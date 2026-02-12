from mcp import MCPClient

class McpSkillsProcessor:
    def __init__(self, rawText):
        self.rawText = rawText
    
    def processPrompt(self):
        prompt = (
            "Znajdz w tekscie umiejetnosci z dziedziny informatyka i programowanie i wypisz je w formie listy, oddzielajac przecinkami." \
            "Umiejetnosci (skille) powinny znajdować sie blisko siebie, byc elementami listy, byc oddzielone przecinkami lub byc w formie tabeli. " \
            "Przeanalizuj ponizszy test i znajdz w nim umiejetnosci"
        )

        prompt += "\n\n" + self.rawText
        mcpClient = MCPClient()
        response = mcpClient.generate(prompt)
        return response