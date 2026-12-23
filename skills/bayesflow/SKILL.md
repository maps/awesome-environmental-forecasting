---
name: bayesflow
description: BayesFlow 2.1, amortised Bayesian inference with neural networks on Keras. Use when you need posteriors for many data sets from one trained network, or port BayesFlow 1.x or 2.0 code.
license: CC0-1.0
metadata:
  package: pypi:bayesflow
  version: "2.1.1"
  checked: "2026-12-23"
  example: ran
---

`pip install bayesflow` installs no backend, and the import fails until JAX, PyTorch or TensorFlow is present. Choose one with the `KERAS_BACKEND` environment variable before the first import. It needs Python 3.12 or 3.13.

Version 2.1 renamed approximators to estimators: `ContinuousApproximator` is `BasicEstimator`, and a workflow keeps its network in `workflow.estimator`. The old class names warn. Networks saved with 2.0 do not load in 2.1, so retrain them. Start with `BasicWorkflow`: raw data go in `summary_variables` with a summary network, and fixed-size statistics go in `inference_conditions` without one. `workflow.sample` returns arrays shaped (data sets, draws, parameters).

```python
import os; os.environ["KERAS_BACKEND"] = "jax"      # pip install bayesflow jax
import numpy as np, bayesflow as bf
def prior(): return dict(theta=np.random.normal(size=2))
def likelihood(theta): return dict(x=np.random.normal(theta, 0.5, size=(20, 2)))
simulator = bf.make_simulator([prior, likelihood])
workflow = bf.BasicWorkflow(
    simulator=simulator, inference_network=bf.networks.FlowMatching(),
    summary_network=bf.networks.DeepSet(),
    inference_variables=["theta"], summary_variables=["x"])
workflow.fit_online(epochs=2, num_batches_per_epoch=30, batch_size=32)
draws = workflow.sample(conditions=simulator.sample(5), num_samples=100)["theta"]
```

Docs: https://bayesflow.org/
