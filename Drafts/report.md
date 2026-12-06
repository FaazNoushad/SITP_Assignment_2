# ROLE OF DIGITAL IMAGE PROCESSING IN DATA SCIENCE

**Institute Name:** Indian Statistical Institute, Bangalore Centre  
**Assignment:** 2  
**Student Name:** TANISH GHOSH  
**Student Roll No.:** BSD-BG-2420  
**Course/Subject:** Signal, Image & Text Processing  
**Submitted to:** Prof. Daya Sagar  

## Abstract

Digital image processing (DIP) is the systematic use of algorithms to acquire, represent, enhance, transform, analyse and interpret images. Data science, in turn, converts data into useful evidence through statistics, computation, machine learning and communication. Images are one of the richest forms of data because a single image may contain millions of measurements arranged in space, colour, time and scale. DIP supplies the methods required to turn those measurements into reliable data; data science supplies the methods required to discover patterns, build predictive models and support decisions from them. This report explains the role of DIP across the data-science lifecycle, from image acquisition and preprocessing to feature engineering, deep learning, evaluation, deployment and responsible use. It discusses the mathematical foundations of digital images, common filtering and segmentation techniques, feature descriptors, convolutional neural networks, and the importance of metadata and domain knowledge. Applications in healthcare, remote sensing, manufacturing, agriculture, security and document analysis show why image data must be treated as both a signal-processing problem and a statistical-learning problem. A compact case study on automated medical-image classification illustrates the complete workflow, including a simple confusion-matrix computation. The report concludes that DIP remains essential even in the age of deep learning: it improves data quality, reduces noise and bias, makes models more efficient and helps scientists interpret results.

**Keywords:** digital image processing, data science, computer vision, feature engineering, machine learning, convolutional neural networks, image analytics.

## 1. Introduction

The modern world continuously produces visual data through cameras, mobile phones, satellites, microscopes, scanners, industrial sensors and medical imaging systems. A photograph, a radiograph or a satellite tile is not merely a picture; it is a structured data object. Its pixels encode measurements of light, colour, reflectance, temperature or other physical quantities. Data science asks questions such as: What is present in the image? How does it differ from other images? Can a future event be predicted? Which pixels explain a decision? Digital image processing provides the bridge between the physical scene and those questions.

Digital image processing is concerned with operations performed on digital images. These operations may be low-level, such as removing sensor noise; mid-level, such as detecting edges and separating objects; or high-level, such as recognising a tumour or classifying land cover. Traditionally, DIP relied on explicit mathematical rules designed by experts. Data science expanded the workflow by combining DIP with exploratory analysis, statistical inference, machine learning and large-scale computing. The result is often called image analytics or computer vision, although DIP is the foundation on which both are built.

The role of DIP in data science is therefore broader than “improving image quality.” It determines what information is preserved, what information is discarded, how measurements are made comparable, and which patterns can be learned. If an image is badly sampled, incorrectly normalised or contaminated by artefacts, even a sophisticated model may learn the wrong relationship. Conversely, an appropriate processing pipeline can make a small dataset useful, reduce computation, improve generalisation and provide interpretable features.

This report has five objectives: first, to describe how images become data; second, to explain the main DIP stages used before modelling; third, to show how processed images support classical and deep-learning methods; fourth, to connect the workflow to real applications and a small case study; and fifth, to discuss limitations, ethics and future directions.

## 2. Digital Images as Data

### 2.1 Representation and acquisition

An image can be modelled as a two-dimensional function (f(x,y)), where (x) and (y) identify spatial position and the function value represents intensity. A digital image is produced by sampling the spatial coordinates and quantising intensity. For a grayscale image of width (M) and height (N), the result is commonly represented by a matrix (I ∈ R^{M×N}). Each matrix element (I(i,j)) is a pixel. In an 8-bit image, an intensity may range from 0 to 255; in a colour image, three channels such as red, green and blue are stored, so the data has dimensions (M×N×3).

Acquisition affects every later analysis step. Resolution controls the smallest visible structure; exposure affects brightness and saturation; the sensor introduces noise; the lens introduces blur and distortion; and illumination changes the apparent colour of an object. Medical images may contain modality-specific artefacts, while satellite images may require atmospheric correction. Consequently, the data scientist must record metadata such as sensor type, acquisition date, spatial resolution, patient or subject group, geographic coordinates and calibration settings.

### 2.2 Image types and dimensionality

Images may be binary, grayscale, colour, multispectral, hyperspectral, depth-based or three-dimensional. A binary image stores a decision such as foreground/background. A grayscale image stores one intensity channel. Multispectral imagery stores a small number of bands, whereas hyperspectral imagery may contain hundreds of narrow wavelength bands. A computed tomography scan is a volume of slices, and a time-lapse sequence adds a temporal dimension. The increasing number of dimensions creates opportunities for richer prediction but also increases memory, computation and overfitting risk.

### 2.3 Why an image is not automatically a useful dataset

Raw pixels are high-dimensional and correlated. Adjacent pixels often describe the same physical surface, while irrelevant background regions may dominate the numerical representation. Pixel values can also change because of lighting, pose, scale, compression or sensor differences even when the underlying object is unchanged. DIP addresses these issues through alignment, normalisation, denoising, enhancement, segmentation and feature extraction. Data science then tests whether the resulting representation is useful for a particular target and population.

## 3. DIP in the Data-Science Lifecycle

The practical workflow is iterative rather than a one-way pipeline. The stages below influence one another: model errors may reveal a preprocessing problem, and exploratory analysis may suggest a better acquisition protocol.

**Figure 1. Image-to-insight workflow**

```text
Physical scene / sensor
          |
          v
 Acquisition + metadata ----> quality checks and sampling audit
          |
          v
 Calibration, resizing, colour conversion, denoising
          |
          v
 Enhancement + segmentation + registration
          |
          v
 Features or learned representation
          |
          v
 Statistics / ML / deep learning model
          |
          v
 Evaluation, interpretation, deployment and monitoring
          ^                                      |
          +---------- feedback and error analysis+
```

### 3.1 Data collection, labelling and quality assurance

The first data-science task is to define the unit of analysis. It may be an entire photograph, an object inside a photograph, a patch, a slice, or a pixel. Labels must match that unit. For example, a crop-level label cannot automatically be assigned to every pixel in the crop. Annotation guidelines should specify boundaries, ambiguous cases and quality checks. Multiple annotators are useful when the task is subjective; agreement measures can reveal whether the target itself is well defined.

Quality assurance includes checking file integrity, image dimensions, missing values, duplicate images, corrupted files, class imbalance and possible leakage. Leakage occurs when nearly identical images, frames from one video or images from the same patient appear in both training and test sets. The resulting score may look impressive but fail in real use. A strong rule is to split data by the independent source—such as patient, machine, field or geographic region—before applying augmentations or learning normalisation statistics.

### 3.2 Preprocessing and standardisation

Preprocessing makes observations comparable. Typical steps include conversion from a camera-specific format to a standard numerical range, resizing to a common shape, correcting orientation, handling missing or saturated pixels, and normalising intensity. For an image (I), min–max normalisation can be written as

\[
I_{norm}(i,j)=\frac{I(i,j)-I_{min}}{I_{max}-I_{min}}.
\]

Standardisation may instead subtract a training-set mean and divide by its standard deviation. The parameters must be learned from the training data only, otherwise information from the test set leaks into the model. Resampling should use an interpolation method appropriate to the task. Smoothing before downsampling reduces aliasing, while nearest-neighbour interpolation may be safer for label masks because it does not create artificial class values.

### 3.3 Noise reduction and restoration

Noise can be caused by photon statistics, electronic sensors, transmission, compression or motion. A mean filter replaces a pixel with the average in a neighbourhood and is effective for mild Gaussian noise, but it blurs edges. A median filter is robust to salt-and-pepper noise because it uses the middle value rather than the arithmetic mean. Gaussian filtering performs a weighted local average. More advanced methods include bilateral filtering, non-local means and wavelet-based denoising. Restoration methods attempt to reverse a known degradation, such as motion blur, using an estimated point-spread function.

The goal is not to make an image visually smooth at any cost. A filter that removes a small lesion, a crack or a crop boundary harms the downstream task. Denoising should therefore be validated with task-specific measures and visual inspection of representative examples.

### 3.4 Enhancement and contrast transformation

**Figure 2. Core digital image processing stages**  
[[FIGURE:figure2_dip_stages.png]]

Enhancement improves the visibility of information already present. Histogram equalisation redistributes intensity values so that the histogram uses more of the available range. Contrast-limited adaptive histogram equalisation (CLAHE) operates on local regions and limits amplification, which can help with uneven illumination. Gamma correction uses (s=c r^\gamma), where (r) is input intensity and (s) is output intensity. A value of γ below one brightens dark regions, while a value above one suppresses them.

Enhancement is not neutral: it changes the data distribution. If a model is trained on heavily enhanced images but deployed on raw images, performance may fall. Every enhancement should be documented, reproducible and included consistently in training and inference.

### 3.5 Geometric operations and registration

Images may need translation, rotation, scaling, cropping or perspective correction. Registration aligns two or more images of the same scene, such as a pre-operative and post-operative scan or satellite images acquired on different dates. A transformation (T) maps coordinates from one image to another. Alignment may be based on corresponding landmarks, intensity similarity or learned features. Good registration makes change detection possible; poor registration can create false changes around every boundary.

## 4. Feature Extraction and Representation

### 4.1 Classical features

Before deep learning became dominant, data scientists designed features that summarised useful properties. Intensity statistics include mean, variance, histogram percentiles and entropy. Shape features include area, perimeter, circularity, aspect ratio and moments. Texture describes local variation and repeated patterns. The gray-level co-occurrence matrix (GLCM) estimates how often pairs of intensity levels occur at a particular distance and direction; contrast, homogeneity, energy and correlation can then be calculated. Local Binary Patterns compare a central pixel with its neighbours and are useful for texture classification.

Edges mark rapid intensity changes. The Sobel operator approximates horizontal and vertical derivatives, while the Canny detector combines smoothing, gradient estimation, non-maximum suppression and hysteresis thresholding. Corners and local keypoints can be described with SIFT or ORB-style descriptors, supporting image matching and object recognition. These features are often lower-dimensional and more interpretable than raw pixels, but they can be sensitive to parameter choices and may not capture complex semantic variation.

### 4.2 Segmentation as data construction

Segmentation assigns pixels or regions to objects or semantic categories. Thresholding is appropriate when foreground and background have separable intensities. Otsu's method selects a threshold that maximises between-class variance. Region growing groups neighbouring pixels according to similarity. Edge-based methods use boundaries, while watershed methods treat an image as a topographic surface. Modern systems often use U-Net-like architectures for semantic segmentation and instance-segmentation models when separate objects must be counted.

Segmentation changes the unit of analysis. After a leaf is isolated from its background, features such as lesion area or colour ratios can be computed on the leaf rather than on the entire photograph. In a manufacturing setting, a segmented component allows the model to measure crack length or missing material. Annotation cost is higher for pixel-level masks, so weakly supervised or interactive methods may be used when full masks are expensive.

### 4.3 Feature selection and dimensionality reduction

Not every extracted feature is useful. Correlated or noisy variables can increase variance and make a model harder to interpret. Selection methods include correlation screening, mutual information, recursive elimination and regularisation. Principal component analysis (PCA) rotates centred variables into orthogonal directions of decreasing variance. PCA can compress multispectral data, but maximum variance is not identical to maximum predictive information. The reduction must therefore be evaluated against the actual objective.

## 5. Machine Learning and Deep Learning

Classical models such as logistic regression, support vector machines, decision trees, random forests and k-nearest neighbours can perform well when features are meaningful and datasets are modest. A typical classical pipeline might segment a fruit, calculate colour and texture descriptors, and use a random forest to classify disease. This pipeline is computationally efficient and offers feature-level explanations.

Convolutional neural networks (CNNs) learn filters directly from data. A convolution combines a local receptive field with a learned kernel:

\[
(I*K)(i,j)=\sum_m\sum_n I(i-m,j-n)K(m,n).
\]

Early layers may learn edges and simple textures; deeper layers combine them into object parts and semantic patterns. Pooling or strided convolution reduces spatial resolution and increases the effective receptive field. Classification networks produce class probabilities, detection networks locate objects with bounding boxes, and segmentation networks produce pixel-level predictions.

Deep learning reduces the need for hand-designed features but does not remove the need for DIP. Images still require calibration, resizing, quality checks, augmentation and appropriate train-test splitting. Transfer learning, in which a network pretrained on a large dataset is adapted to a specific task, is especially valuable when labelled domain data is limited. Augmentation such as rotation, crop, brightness change, blur or horizontal flip can improve invariance, but it must preserve the meaning of the label. A vertical flip may be valid for a road scene but invalid for text or a medical image with directional anatomy.

Classical DIP also remains visible inside modern AI systems. A convolutional layer is a bank of learned spatial filters, while image pyramids, geometric warps, histogram correction, morphological hole-filling and non-maximum suppression are commonly used before or after a neural network. This combination is valuable because the learned model provides flexibility and the engineered operations provide geometric constraints, efficiency and interpretability.

**Figure 3. How a convolutional neural network builds visual features**  
[[FIGURE:figure3_cnn_pipeline.png]]

Model evaluation should reflect the real cost of errors. Accuracy is useful for balanced classes, but precision, recall, specificity, F1-score and area under a suitable curve are often more informative. For a binary classifier,

\[
Precision=\frac{TP}{TP+FP},\qquad Recall=\frac{TP}{TP+FN}.
\]

Calibration is also important: a predicted probability of 0.8 should correspond to roughly 80% positives among comparable cases. Cross-validation, confidence intervals and external test sets provide stronger evidence than one random split. Error analysis should inspect false positives and false negatives by lighting, device, geography, demographic group and object size.

## 6. Applications and Case Studies

### 6.1 Healthcare and biomedical imaging

Radiographs, magnetic resonance images, CT scans, ultrasound and microscopy produce high-value image data. DIP can remove noise, align slices, enhance contrast, segment organs and quantify lesions or cell morphology. A useful extension is **radiomics**: an image is treated as a measurement instrument from which intensity, shape and texture features are extracted and combined with clinical variables. For example, tumour volume, boundary irregularity and local texture can become predictors of prognosis or treatment response. Data science can then assist in screening, prognosis, treatment planning and population-level research. The clinical context makes validation critical. A model must be tested across hospitals, devices and patient populations; a high laboratory score cannot by itself justify autonomous diagnosis. Human oversight, uncertainty reporting, privacy protection and prospective evaluation are essential.

### 6.2 Remote sensing and climate analysis

Satellite and drone imagery support crop mapping, deforestation monitoring, urban growth analysis, flood assessment and estimation of vegetation health. Atmospheric correction and geometric registration are central DIP steps. In precision agriculture, the Normalised Difference Vegetation Index (NDVI) uses red and near-infrared reflectance:

\[
NDVI=\frac{NIR-Red}{NIR+Red}.
\]

Higher values generally indicate healthier vegetation, although soil, atmospheric conditions and crop type must be considered. A practical pipeline masks field boundaries, smooths NDVI over time, and combines the resulting growth curve with temperature, rainfall and soil data to forecast yield. Similar image-processing ideas support satellite-based poverty estimation and economic monitoring: a night-light raster can be calibrated, de-noised and aggregated before being related to population or regional output. Classification and change-detection models can process large areas, while uncertainty maps identify regions requiring field verification.

### 6.3 Manufacturing and predictive maintenance

Industrial cameras inspect welds, surfaces, labels, components and packaging. DIP can control illumination, remove lens distortion, detect edges and isolate a component. A classifier may identify defect categories, while a segmentation model measures the defect's area. If images are collected over time, defect rates can be combined with machine telemetry to predict maintenance needs. In this setting, false negatives may be much more expensive than false positives, so threshold selection should reflect production risk.

### 6.4 Agriculture and food quality

Leaf and fruit images can reveal disease symptoms, maturity, nutrient stress and physical damage. Colour correction and background segmentation are often decisive because outdoor lighting changes substantially. Combining image features with weather, soil and location data creates a multimodal data-science system. Such systems should report confidence and be tested across crop varieties rather than assuming that a model trained on one farm generalises everywhere.

### 6.5 Documents, security and everyday services

Document analysis uses binarisation, deskewing, layout detection, optical character recognition and language models. The same principles support invoice extraction, archival search and form processing. In security and identity applications, image processing may be used for face or object recognition, but the risks of surveillance, demographic bias and misuse are significant. Technical accuracy alone does not establish that deployment is socially acceptable.

### 6.6 Mini case study: classifying defective manufactured parts

Consider a small inspection system that classifies images of a machined part as **acceptable** or **defective**. The camera is fixed, but brightness varies across shifts. The workflow is: (1) capture the image and record the machine, time and lighting; (2) crop to the inspection region; (3) correct illumination using a reference image; (4) apply mild denoising; (5) resize to a standard input; (6) use augmentation only on the training set; (7) train a CNN or a classical texture-based model; and (8) evaluate by machine and production batch, not by random image alone.

Suppose an independent test set gives the following confusion matrix:

|                  | Predicted acceptable | Predicted defective |
|------------------|----------------------|---------------------|
| Actual acceptable| 90                   | 10                  |
| Actual defective  | 5                    | 45                  |

**Figure 4. Inspection-classification confusion matrix**  
[[FIGURE:figure4_confusion_matrix.png]]

Here (TP=45), (TN=90), (FP=10), and (FN=5). Accuracy is ((45+90)/150=0.90), or 90%. Precision for the defective class is (45/(45+10)=0.818), and recall is (45/(45+5)=0.90). The recall shows that the system finds 90% of defects, but the precision shows that some acceptable parts are unnecessarily rejected. If missing a defect is more costly than rejecting a good part, the operating threshold may be lowered to increase recall. The decision should be made with production and safety requirements, not with accuracy alone.

Error analysis may reveal that the five missed defects are small cracks and that the ten false alarms occur under low illumination. That evidence directs the next DIP iteration: increase image resolution for the crack region, improve lighting calibration and collect more low-light examples. This illustrates the central relationship between DIP and data science: model results guide improvements in the measurement process.

## 7. Benefits, Limitations and Responsible Practice

The principal benefits of DIP in data science are improved data quality, reduced dimensionality, better invariance to nuisance factors, meaningful feature construction, computational efficiency and interpretability. A well-designed segmentation step may allow a model to focus on the object rather than the background. A simple histogram or texture feature may be sufficient for a small, well-controlled problem. Processing can also make results reproducible by specifying exactly how raw measurements become model inputs.

However, preprocessing may introduce bias. Cropping can remove clinically relevant context, aggressive smoothing can erase rare defects, and contrast enhancement can make a model dependent on a particular device. Labels may be noisy or reflect historical decisions rather than ground truth. Dataset imbalance may cause a model to perform well on common cases and poorly on rare but important cases. Privacy risks arise when images contain faces, documents, locations or medical information. Security risks include adversarial perturbations and data poisoning.

Responsible practice requires data minimisation, consent where appropriate, secure storage, access control, de-identification, documentation and an audit trail. A dataset card or model card should describe the source population, intended use, known limitations, preprocessing and evaluation conditions. Human review should remain available when decisions affect health, employment, education, safety or access to services. Interpretability tools such as saliency maps, occlusion tests or example-based explanations can support investigation, but a heatmap is not proof of causal reasoning. The system's evidence should be checked against domain knowledge.

## 8. Emerging Directions

Self-supervised learning is reducing dependence on manual labels by learning from relationships within unlabelled images. Vision transformers model long-range relationships and can complement convolutional methods. Foundation models and multimodal systems connect images with text, measurements and instructions. Edge AI moves processing closer to the camera, lowering latency and protecting sensitive data, but it requires efficient models and careful hardware validation. Federated learning may enable several institutions to train a shared model without centralising raw images, although privacy leakage and system heterogeneity remain concerns.

Another important direction is scientific and causal image analysis. Instead of only predicting a label, researchers seek quantitative measurements, uncertainty, physical explanations and mechanisms. Combining images with sensor streams, electronic records, geographic information and time series can produce more complete models. The future of image-based data science is therefore not simply larger neural networks; it is better measurement, stronger experimental design, trustworthy evaluation and closer collaboration between domain experts and computational scientists.

### 8.1 Reproducibility and deployment

An image model is a complete system, not only a saved set of weights. Reproducibility requires recording the image source, software versions, random seeds, preprocessing parameters, annotation instructions, data splits and evaluation scripts. A useful experiment log should state whether an image was rotated before or after cropping, whether normalisation used global or per-image statistics, and which images were excluded. These details can change results substantially. Versioned datasets and checksums help verify that an experiment is being repeated on the same data.

Deployment introduces a second set of challenges. A model may receive images with a different camera, compression level, field of view or lighting condition than those used during training. Monitoring should therefore track input distributions, missing metadata, confidence, class frequencies and error samples. If performance drifts, the system may need recalibration, new labels or retraining. A human-in-the-loop workflow can route low-confidence cases to an expert and use corrected decisions as carefully governed feedback. This makes the system safer and also reveals new failure modes that were not visible in a static test set. In a scientific setting, the deployed model should preserve the original image and processing trace so that every reported result remains auditable.

## 9. Conclusion

Digital image processing is a foundational component of data science whenever the data is visual. It converts sensor output into reliable, comparable and analyzable observations through sampling, calibration, enhancement, denoising, registration, segmentation and feature extraction. Classical machine learning benefits from carefully designed image features, while deep learning benefits from clean inputs, appropriate augmentation and disciplined evaluation. Applications in healthcare, remote sensing, manufacturing, agriculture and document analysis show that the most valuable systems combine domain knowledge, signal processing and statistical learning.

The main lesson is that a prediction model cannot compensate for an undefined target, a biased sample, poor acquisition or hidden leakage. DIP determines what the model is allowed to see, and data science determines whether what it sees supports a valid conclusion. A successful image-analytics project should therefore be judged not only by its score, but also by the quality of its measurements, reproducibility, interpretability, fairness, uncertainty and usefulness in the real setting. In this integrated form, DIP enables data science to turn images into evidence for better decisions.

## 10. Practical Checklist for an Image-Based Data-Science Project

A reliable project should answer the following questions before a model is trusted. First, what physical quantity does each pixel represent, and how were the sensor, resolution, illumination and calibration recorded? Second, what is the unit of analysis: a complete image, a patch, an object, a slice, or an individual pixel? Third, are the labels consistent with that unit, and were ambiguous examples reviewed by more than one annotator? Fourth, were duplicate images and near-identical frames kept out of the test set before augmentation? Fifth, does every preprocessing operation have a documented reason, and can the same operation be reproduced during deployment? Sixth, are performance and uncertainty reported separately for different devices, locations, classes and subject groups?

This checklist connects technical quality with scientific validity. A high score is not convincing if the test images came from the same patient, machine or field as the training images. Similarly, a visually pleasing enhancement is not automatically beneficial if it removes a small defect or changes a clinically meaningful intensity. Error analysis should therefore be treated as a measurement audit: inspect representative false positives and false negatives, trace them back through acquisition and preprocessing, and decide whether the remedy is a new filter, a better label, a new sampling protocol or a different model. Keeping the original image, processed image, prediction, confidence and processing version together creates an auditable record. This discipline makes DIP a dependable part of data science rather than an invisible collection of arbitrary transformations.

## References

1. Gonzalez, R. C., & Woods, R. E. (2018). *Digital Image Processing* (4th ed.). Pearson.
2. Szeliski, R. (2022). *Computer Vision: Algorithms and Applications* (2nd ed.). Springer.
3. Jain, A. K. (1989). *Fundamentals of Digital Image Processing*. Prentice Hall.
4. Bishop, C. M. (2006). *Pattern Recognition and Machine Learning*. Springer.
5. Goodfellow, I., Bengio, Y., & Courville, A. (2016). *Deep Learning*. MIT Press.
6. LeCun, Y., Bengio, Y., & Hinton, G. (2015). Deep learning. *Nature, 521*, 436–444.
7. Krizhevsky, A., Sutskever, I., & Hinton, G. E. (2012). ImageNet classification with deep convolutional neural networks. *Advances in Neural Information Processing Systems, 25*.
8. Ronneberger, O., Fischer, P., & Brox, T. (2015). U-Net: Convolutional networks for biomedical image segmentation. *MICCAI*, 234–241.
9. Otsu, N. (1979). A threshold selection method from gray-level histograms. *IEEE Transactions on Systems, Man, and Cybernetics, 9*(1), 62–66.
10. Canny, J. (1986). A computational approach to edge detection. *IEEE Transactions on Pattern Analysis and Machine Intelligence, 8*(6), 679–698.
11. Haralick, R. M., Shanmugam, K., & Dinstein, I. (1973). Textural features for image classification. *IEEE Transactions on Systems, Man, and Cybernetics, 3*(6), 610–621.
12. Shorten, C., & Khoshgoftaar, T. M. (2019). A survey on image data augmentation for deep learning. *Journal of Big Data, 6*, 60.
13. Litjens, G., et al. (2017). A survey on deep learning in medical image analysis. *Medical Image Analysis, 42*, 60–88.
14. UNESCO. (2021). *Recommendation on the Ethics of Artificial Intelligence*.
15. Mitchell, M., et al. (2019). Model cards for model reporting. *FAT* conference, 220–229.
16. Gillies, R. J., Kinahan, P. E., & Hricak, H. (2016). Radiomics: Images are more than pictures, they are data. *Radiology, 278*(2), 563–577.
17. Lobell, D. B., et al. (2015). A scalable satellite-based crop yield mapper. *Remote Sensing of Environment, 164*, 324–333.
18. Henderson, J. V., Storeygard, A., & Weil, D. N. (2012). Measuring economic growth from outer space. *American Economic Review, 102*(2), 994–1028.

