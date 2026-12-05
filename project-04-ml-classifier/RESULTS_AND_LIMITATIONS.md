# Results and limitations

The depth-limited Decision Tree achieved **77.7% accuracy** on a stratified 20% holdout set, compared with a **61.5% majority-class baseline**. The confusion matrix is `[[101, 9], [31, 38]]`. The result is useful for learning but not for real-world decisions: the dataset is small, historically specific and omits many factors.

## Overfitting controls

- Maximum tree depth is limited to 4.
- Each leaf needs at least 5 samples.
- Evaluation uses unseen holdout data.
- `random_state=42` makes the split and model reproducible.

## Ethical note

This model is a historical educational demonstration. It must not be used to assign safety, insurance, travel or eligibility decisions to people.
