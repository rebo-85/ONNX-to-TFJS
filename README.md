# ONNX to TensorFlow.js Conversion

This project provides a simple way to convert ONNX models to TensorFlow.js format.

## Project Structure

```
onnx-to-tfjs-workspace
├── src
│   ├── models
│   │   └── sample_model.onnx
│   └── convert_onnx_to_tfjs.py
├── requirements.txt
├── setup.py
<!-- └── README.md -->
```

## Installation

To set up the environment, install the required packages using pip:

```
pip install -r requirements.txt
```

## Usage

Put your `.onnx` models in `src/models/`.  
Run:

```
python src/convert_onnx_to_tfjs.py
```

All `.onnx` files in `src/models/` will be converted to TensorFlow.js format in `tfjs_models/`.

Example:

```
python src/convert_onnx_to_tfjs.py
```

> **Note:**  
> If you install `tensorflow_decision_forests`, you may encounter errors during conversion.  
> To avoid this, open  
> `venv/Lib/site-packages/tensorflowjs/converters/tf_saved_model_conversion_v2.py`  
> and comment out the line:
>
> ```python
> # import tensorflow_decision_forests
> ```
>
> This import is not required for most workflows and can cause compatibility issues.

## Contributing

Feel free to submit issues or pull requests for improvements or bug fixes.
