import matplotlib.pyplot as plt


def generate_bias_chart(bias_results):

    labels = ["Anchoring","Herding","Confirmation"]

    values = [
        bias_results["anchoring"],
        bias_results["herding"],
        bias_results["confirmation"]
    ]

    fig, ax = plt.subplots()

    ax.bar(labels, values)

    ax.set_title("Bias Detection Statistics")

    return fig