from data_ingestion import load_images_from_folder
from inference_pytorch_consumer import load_model, run_inference
from analysis_visualization import analyze_results, visualize_analysis
import os

def main():
    print("🌾 SMART PEST DETECTION SYSTEM STARTED 🌾\n")

    folder_path = input("📁 Enter the image folder path: ").strip()
    if not os.path.exists(folder_path):
        print("❌ Folder not found. Please check the path.")
        return

    # Load Model
    model = load_model("model.pkl")

    # Load Images
    image_files = load_images_from_folder(folder_path)
    if not image_files:
        return

    # Run Inference
    predictions = []
    for img in image_files:
        result = run_inference(model, img)
        print(f"{os.path.basename(img)} → {result}")
        predictions.append(result)

    # Analyze & Visualize
    stats = analyze_results(predictions)
    visualize_analysis(stats)

if __name__ == "__main__":
    main()
