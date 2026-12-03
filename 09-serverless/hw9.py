import onnxruntime as ort

session = ort.InferenceSession(
    "hair_classifier_v1.onnx",
    providers=["CPUExecutionProvider"],
)

inputs = session.get_inputs()
outputs = session.get_outputs()

print("input :", inputs[0].name, inputs[0].shape, inputs[0].type)
print("output:", outputs[0].name, outputs[0].shape, outputs[0].type)
