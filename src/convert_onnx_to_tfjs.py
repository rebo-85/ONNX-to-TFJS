import onnx
import onnx_tf.backend as onnx_tf_backend
import tensorflowjs as tfjs
import tempfile
import os


def convert_onnx_model_to_tfjs(onnx_path, tfjs_dir):
    onnx_model = onnx.load(onnx_path)
    tf_rep = onnx_tf_backend.prepare(onnx_model)
    tmp_dir = tempfile.mkdtemp()
    tf_saved_model_dir = os.path.join(tmp_dir, "saved_model")
    tf_rep.export_graph(tf_saved_model_dir)
    tfjs.converters.convert_tf_saved_model(tf_saved_model_dir, tfjs_dir)
    print("TFJS model written to:", tfjs_dir)


if __name__ == "__main__":
    models_dir = "src/models"
    for filename in os.listdir(models_dir):
        if filename.endswith(".onnx"):
            onnx_path = os.path.join(models_dir, filename)
            tfjs_dir = os.path.join(
                "tfjs_models", os.path.splitext(filename)[0])
            if not os.path.exists(tfjs_dir):
                os.makedirs(tfjs_dir)
            convert_onnx_model_to_tfjs(onnx_path, tfjs_dir)
