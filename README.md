# ADReFCC

**Revisiting Fine-Grained Crowd Counting: A High-Diversity, High-Density Benchmark and An Adaptively Distribution-Regularized Baseline**

Zihan Zhang, Mengyin Liu, Baolin Li, Zhenquan Mao, Yuxin Liu, Manqiu Kang, Xinyu Lin, and Chao Zhu

Two crowd estimates can agree on the total number of people and disagree on how many are walking, sitting, or riding. This project introduces **FCC-HDD**, a dataset and benchmark for counting people by category, and **ADReFCC**, a baseline that uses head locations to guide crowd density estimation during training.

[Dataset](#fcc-hdd-dataset) · [Method](#adrefcc-method) · [Counting example](#counting-example) · [Release](#release)

## FCC-HDD dataset

**Fine-Grained Crowd Counting with Higher Diversity and Density (FCC-HDD)** pairs each annotated head location with a category label. Compared with the original FCC benchmark, FCC-HDD adds two tasks, expands scene coverage for two existing tasks, and increases the maximum number of people per image from **344 to 6,384**.

| Performers / Audience | Standing / Sitting / Walking / Riding |
|:---:|:---:|
| ![Two public events with separate density maps for audience members and performers](assets/roles.png) | ![Four category maps and close-ups of people at a street intersection](assets/activities.png) |
| The audience dominates the stadium scene, while performers fill the center of the indoor venue. | The same street scene is shown once for each category, with close-ups of the annotated regions. |

### Dataset statistics

The six subsets below are used in the main experiments. Towards/Away New and Standing/Sitting Extended take the place of their original FCC counterparts.

| Subset | Status | Images | Categories | Mean people/image | Max people/image |
|:---|:---|---:|---:|---:|---:|
| Standing/Sitting/Walking/Riding | New task | 634 | 4 | 132 | 543 |
| Performers/Audience | New task | 420 | 2 | 362 | 6,384 |
| Towards/Away New | Expanded scene coverage | 548 | 2 | 63 | 1,036 |
| Standing/Sitting Extended | Expanded scene coverage | 973 | 2 | 55 | 540 |
| Waiting/Not waiting | Original FCC | 420 | 2 | 22 | 65 |
| Violent/Non-violent | Original FCC | 412 | 2 | 23 | 344 |

## ADReFCC method

![ADReFCC architecture showing density estimation, category segmentation, and training-time point distribution matching](assets/framework.png)

**Adaptive Distribution-Regularized Fine-Grained Crowd Counting (ADReFCC)** uses a shared ConvNeXt backbone to estimate crowd density and category probabilities. After complementary refinement, the model allocates density to each foreground category. Summing a category's density map gives its predicted count.

During training, **Adaptive Distribution Regularization (ADRe)** complements Gaussian density supervision with the original head locations. It constrains the spatial distribution of the refined total density in two ways:

- **Optimal transport (OT)** accounts for how far predicted mass lies from annotated heads.
- **Total variation (TV)** compares the predicted and annotated proportions of people in corresponding grid cells.

The network learns a separate weight for each constraint under logarithmic regularization. At inference, the model takes an image alone and predicts the category counts.

## Counting example

In the four-category example below, both rows sum to **51 people**. The model overcounts standing and riding by three people in total, offsetting the three people missing from the walking count.

| Source | Standing | Sitting | Walking | Riding | Total |
|:---|---:|---:|---:|---:|---:|
| Ground truth | 3 | 1 | 44 | 3 | 51 |
| ADReFCC | 4 | 1 | 41 | 5 | 51 |

<details>
<summary>View the density maps for this example</summary>

<img src="assets/counting-example.png" alt="FCC, DSR, ADReFCC and ground-truth category density maps for the same street scene" width="490">

</details>

Run the standalone [metric example](counting_example.py) with Python 3.8 or later. It uses the counts displayed in the figure and requires no dataset, model weights, or third-party packages.

```bash
python counting_example.py
```

```text
Category     Ground truth  Prediction  Absolute error
Standing                3           4               1
Sitting                 1           1               0
Walking                44          41               3
Riding                  3           5               2
Total                  51          51
CMAE: 1.50
OMAE: 0.00
```

For this single image, **category-averaged mean absolute error (CMAE)** is the mean of the four absolute errors: (1 + 0 + 3 + 2) / 4 = 1.50. **Overall mean absolute error (OMAE)** uses the difference between the two totals, so it is zero. The benchmark averages these errors over the test images.

## Release

The manuscript is currently under submission. We will publicly release the full FCC-HDD dataset and ADReFCC source code in this repository upon acceptance.
