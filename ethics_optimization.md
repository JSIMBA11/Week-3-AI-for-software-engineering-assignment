# Ethics & Optimization

## Ethical Considerations

### MNIST Model Biases
- Limited to Western/Arabic numerals  
- May not recognize diverse handwriting styles  
- Potential age bias (digit writing styles vary by age)  

### Amazon Reviews Biases
- Language bias (English-only)  
- Cultural context missing  
- Product availability bias (Western markets)  

---

## Mitigation Strategies

- Use [**TensorFlow Fairness Indicators**](https://www.tensorflow.org/responsible_ai/fairness_indicators) to audit model performance across subgroups  
- Implement [**spaCy's rule-based systems**](https://spacy.io/usage/rule-based-matching) to flag potentially biased language  
- Diversify training data with:
  - International digit styles (for MNIST)
  - Multilingual and culturally diverse reviews (for Amazon dataset)

---


---

## Supporting References

- [TensorFlow Fairness Indicators Documentation](https://www.tensorflow.org/responsible_ai/fairness_indicators)  
- [spaCy Rule-Based Matching Guide](https://spacy.io/usage/rule-based-matching)  
- [Google ML Fairness Overview](https://developers.google.com/machine-learning/fairness-overview)

---


