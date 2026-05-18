import random
from transformers import pipeline

class FakeNewsModel:
    def __init__(self):
        print("Loading AI Transformer model (BERT)...")
        # Load a pre-trained, fine-tuned Fake News Detection model
        # bert-tiny is very fast and lightweight for a prototype
        try:
            self.classifier = pipeline(
                "text-classification", 
                model="mrm8488/bert-tiny-finetuned-fake-news-detection"
            )
            print("AI Model loaded successfully.")
        except Exception as e:
            print(f"Error loading AI model: {e}. Falling back to keyword mode.")
            self.classifier = None

        self.sensational_words = ["shocking", "breaking", "you won't believe", "mind-blowing", "secret", "scandal", "hoax"]
        self.verified_sources = ["bbc", "cnn", "al jazeera", "geo news", "ary news", "ny times", "new york times", "reuters"]

    def predict(self, text: str) -> dict:
        text_lower = text.lower()
        is_verified = False
        source_name = ""

        # 1. Check for Verified Sources (Priority Layer)
        for source in self.verified_sources:
            if source in text_lower:
                is_verified = True
                source_name = source.upper()
                break

        # 2. Use AI Transformer for Prediction
        if self.classifier:
            try:
                # AI analyzes the text (we only send the first 512 chars to avoid model limits)
                result = self.classifier(text[:512])[0]
                ai_label = result['label'] # 'fake' or 'real'
                confidence = result['score']
                
                # Map AI labels to probability (0.0 to 1.0)
                if ai_label.lower() == 'fake':
                    fake_probability = confidence
                else:
                    fake_probability = 1.0 - confidence
            except Exception as e:
                print(f"AI Prediction error: {e}")
                fake_probability = 0.5
        else:
            # Fallback to simple logic if AI didn't load
            fake_probability = 0.3
            found_words = [word for word in self.sensational_words if word in text_lower]
            if found_words:
                fake_probability += 0.4
            
        # 3. Final Decision Logic
        if is_verified:
            # Whitelist always wins
            final_label = "VERIFIED"
            final_prob = min(fake_probability, 0.15) # Hard cap risk for trusted sources
            reason = f"Verified News Source: {source_name}"
        else:
            final_prob = fake_probability
            if final_prob > 0.7:
                final_label = "FAKE"
                reason = "AI Model detected high probability of misinformation."
            elif final_prob > 0.4:
                final_label = "UNCERTAIN"
                reason = "AI detected suspicious patterns or biased language."
            else:
                final_label = "REAL"
                reason = "AI analysis indicates reliable news content."

        return {
            "prediction": final_label,
            "confidence": round(float(final_prob), 2),
            "reason": reason
        }
