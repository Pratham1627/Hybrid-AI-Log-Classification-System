import pandas as pd
from fastapi import FastAPI, UploadFile, HTTPException, File
from fastapi.responses import FileResponse

from src.classify import classify

app = FastAPI()

@app.post("/classify/")
async def classify_logs(
    file: UploadFile = File(...)):
    if not file.filename.endswith('.csv'):
        raise HTTPException(status_code=400, detail="File must be a CSV.")

    try:
        # Read the uploaded csv
        df = pd.read_csv(file.file)
        if "source" not in df.columns or "log_message" not in df.columns:
            raise HTTPException(status_code=400, detail="CSV must contain 'source' and 'log_message' columns.")

        original_count = len(df)
        df = df.dropna(subset=["source", "log_message"])
        dropped = original_count - len(df)
        if dropped > 0:
            print(f"Warning: {dropped} rows dropped due to missing values")

        # Perform classification
        df["target_label"] = classify(list(zip(df["source"], df["log_message"])))

        print(df.head())

        # Save the modified file
        output_file = "src/resources/output.csv"
        df.to_csv(output_file, index=False)
        print("File saved to output.csv")
        return FileResponse(output_file, media_type="text/csv", filename="classified_logs.csv")

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        file.file.close()
