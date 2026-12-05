from __future__ import annotations
import torch
import torch.nn.functional as F

def grad_cam(model, input_tensor, target_layer, target_class: int):
    """Compute normalized Grad-CAM for one output class.

    This is an exploratory visualization, not proof of disease localization
    or model reasoning. Use a model/layer combination validated for the task.
    """
    activations, gradients = [], []
    def forward_hook(_module, _inputs, output):
        activations.append(output)
    def backward_hook(_module, _grad_input, grad_output):
        gradients.append(grad_output[0])
    forward_handle = target_layer.register_forward_hook(forward_hook)
    backward_handle = target_layer.register_full_backward_hook(backward_hook)
    try:
        model.zero_grad(set_to_none=True)
        logits = model(input_tensor)
        if logits.ndim != 2 or target_class < 0 or target_class >= logits.shape[1]:
            raise ValueError("target_class is outside the model output range")
        logits[:, target_class].sum().backward()
        activation, gradient = activations[0], gradients[0]
        weights = gradient.mean(dim=(2, 3), keepdim=True)
        cam = torch.relu((weights * activation).sum(dim=1, keepdim=True))
        cam = F.interpolate(cam, size=input_tensor.shape[-2:], mode="bilinear", align_corners=False)
        minimum, maximum = cam.amin(dim=(2,3), keepdim=True), cam.amax(dim=(2,3), keepdim=True)
        return (cam - minimum) / (maximum - minimum).clamp_min(1e-8)
    finally:
        forward_handle.remove()
        backward_handle.remove()
