import json

from services.document_parser import ExtractResumeText
from services.resume_extractor import extractResumeInformation


FilePath= "resumes/BibekGhosh.pdf"

# Step 1 : Extract raw text from resume
resumeText= ExtractResumeText(FilePath)

print("======\nExtracting resume information using groq:=======")

# step 2: send extracted text to Groq
resumeData = extractResumeInformation(resumeText)

#step 3 Display structured Json
print(json.dumps(resumeData, indent=4))

# Step 4: Save JSON output
with open("output/resume_data.json","w", encoding="utf-8") as file:
    json.dump(resumeData, file, indent=4, ensure_ascii=False)

print("\nResume information extracted Successfully !")

