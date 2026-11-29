def calculate_parameters(layers: list[dict]) -> int:
    """
    Calculate the total number of trainable parameters in a neural network.

    Args:
        layers: List of dictionaries, each describing a layer.

    Returns:
        Total number of trainable parameters (int).
    """
    # Your co
    num=0
    for i in range(len(layers)):
        if "input_size" in layers[i].keys():
            input_size=layers[i]["input_size"]
        else:
            input_size=layers[i]["in_channels"]
        if "output_size" in layers[i].keys():
            output_size=layers[i]["output_size"]
        else:
            output_size=layers[i]["out_channels"]
        if "bias" in layers[i].keys():
            bias=int(layers[i]["bias"])

        else:
            bias=1
        if layers[i].get("type") == "conv2d":
            num=input_size*output_size*(layers[i]["kernel_size"]**2)+output_size*bias+num
        else:
            num=input_size*output_size+output_size*bias+num

    return num

