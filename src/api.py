from fastapi import FastAPI, File, UploadFile, HTTPException
from src import parser


app = FastAPI()


@app.post("/analyze-fasta")
async def   analyze_fasta(file: UploadFile = File(...)):
    content = await file.read()
    text = content.decode(encoding="UTF-8", errors="replace").strip()

    if not text:
        raise HTTPException(status_code=400, detail="No file")

    return parser.parse_fasta_text(text)

