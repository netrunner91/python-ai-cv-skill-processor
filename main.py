from skill import SkillDbReader
from settings import get_db_config
from reader import MyPdfReader
from mcpSkilssProcessor import McpSkillsProcessor

config = get_db_config()


def getSkillsFromDb():
    x = SkillDbReader(config["connString"], config["table"], config["column"])
    skills = x.read_skills()
    return skills

def queryMCP(rawText):
    mcp = McpSkillsProcessor(rawText)
    return mcp.processPrompt()

reader = MyPdfReader("sample.pdf")
pdfText = reader.read_pdf("sample.pdf")
#print(pdfText)
print("processing...")
print(queryMCP(pdfText))