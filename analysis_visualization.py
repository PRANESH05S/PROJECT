import matplotlib.pyplot as plt

def analyze_results(predictions):
    total = len(predictions)
    pest_count = predictions.count("Pest Detected")
    pest_rate = (pest_count / total) * 100 if total > 0 else 0

    print("\n📊 Analysis Summary:")
    print(f"Total Images: {total}")
    print(f"Pest Detected: {pest_count}")
    print(f"Pest-Free: {total - pest_count}")
    print(f"Pest Rate: {pest_rate:.2f}%")

    return {"total": total, "pest_detected": pest_count, "pest_rate": pest_rate}

def visualize_analysis(stats):
    labels = ["Pest Detected", "No Pest"]
    values = [stats["pest_detected"], stats["total"] - stats["pest_detected"]]
    plt.bar(labels, values, color=['red', 'green'])
    plt.title("Pest Detection Summary")
    plt.xlabel("Condition")
    plt.ylabel("Number of Images")
    plt.show()
