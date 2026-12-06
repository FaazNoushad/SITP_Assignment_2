from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
import numpy as np

ROOT = Path(__file__).parent
OUT = ROOT / 'figures'
OUT.mkdir(exist_ok=True)
BLUE, TEAL, GOLD, INK, PALE = '#145DA0', '#0F8B8D', '#F4B942', '#183642', '#EAF3F8'

def save(fig, name):
    fig.savefig(OUT / name, dpi=220, bbox_inches='tight', facecolor='white')
    plt.close(fig)

def box(ax, x, y, w, h, text, color=BLUE, fs=10):
    patch = FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.02,rounding_size=0.03',
                           linewidth=1.5, edgecolor=color, facecolor=PALE)
    ax.add_patch(patch)
    ax.text(x+w/2, y+h/2, text, ha='center', va='center', fontsize=fs, color=INK, weight='bold', wrap=True)

def workflow():
    fig, ax = plt.subplots(figsize=(10, 3.2)); ax.axis('off'); ax.set_xlim(0, 10.6); ax.set_ylim(0, 3.2)
    labels = [('Scene / sensor', 0.2, GOLD), ('Acquire +\nmetadata', 2.0, BLUE), ('DIP\npreprocess', 3.8, TEAL), ('Features /\nrepresentation', 5.6, BLUE), ('Model +\nevaluation', 7.4, TEAL), ('Decision +\nmonitoring', 9.0, GOLD)]
    for i, (t, x, c) in enumerate(labels):
        box(ax, x, 1.4, 1.25 if i < 5 else 1.0, 0.8, t, c, 8.5)
        if i < len(labels)-1:
            x2 = labels[i+1][1]-0.05
            ax.add_patch(FancyArrowPatch((x+1.25 if i < 5 else x+1.0, 1.8), (x2, 1.8), arrowstyle='-|>', mutation_scale=13, color=INK, linewidth=1.5))
    ax.annotate('feedback: error analysis improves acquisition and preprocessing', xy=(5, 1.15), xytext=(5, 0.35), ha='center', fontsize=9, color=INK,
                arrowprops=dict(arrowstyle='->', color=TEAL, connectionstyle='arc3,rad=-0.25'))
    ax.set_title('Figure 1. From visual measurements to data-science decisions', fontsize=13, weight='bold', color=INK, pad=8)
    save(fig, 'figure1_workflow.png')

def dip_stages():
    fig, ax = plt.subplots(figsize=(9, 4.0)); ax.axis('off'); ax.set_xlim(0, 9); ax.set_ylim(0, 4)
    stages = [('Raw image', GOLD), ('Denoise +\ncalibrate', BLUE), ('Enhance\ncontrast', TEAL), ('Segment\nobjects', BLUE), ('Measure\nfeatures', TEAL)]
    for i, (t, c) in enumerate(stages):
        x = 0.25 + i*1.75
        box(ax, x, 2.35, 1.25, 0.8, t, c, 9)
        if i < 4:
            ax.add_patch(FancyArrowPatch((x+1.25, 2.75), (x+1.68, 2.75), arrowstyle='-|>', mutation_scale=12, color=INK, linewidth=1.3))
    ax.text(0.25, 1.95, 'What changes?', fontsize=9, weight='bold', color=INK)
    notes = ['pixels', 'noise / scale', 'visibility', 'regions', 'numbers']
    for i, t in enumerate(notes): ax.text(0.85+i*1.75, 1.55, t, ha='center', fontsize=8, color=BLUE)
    ax.text(4.5, 0.7, 'DIP makes the physical measurement reproducible, comparable and model-ready.', ha='center', fontsize=10, color=INK,
            bbox=dict(boxstyle='round,pad=0.4', facecolor='#FFF7E0', edgecolor=GOLD))
    ax.set_title('Figure 2. Core digital image processing stages', fontsize=13, weight='bold', color=INK, pad=8)
    save(fig, 'figure2_dip_stages.png')

def cnn():
    fig, ax = plt.subplots(figsize=(10, 3.8)); ax.axis('off'); ax.set_xlim(0, 10.6); ax.set_ylim(0, 4)
    items = [('Input\nimage', 0.25, GOLD), ('Convolution\n+ activation', 2.0, BLUE), ('Pooling /\nstride', 3.75, TEAL), ('Deeper\nfeatures', 5.5, BLUE), ('Classifier\nhead', 7.25, TEAL), ('Class\nprobability', 8.95, GOLD)]
    for i, (t, x, c) in enumerate(items):
        box(ax, x, 1.65, 1.15, 0.85, t, c, 8.5)
        if i < len(items)-1:
            ax.add_patch(FancyArrowPatch((x+1.15, 2.08), (items[i+1][1]-0.06, 2.08), arrowstyle='-|>', mutation_scale=12, color=INK, linewidth=1.4))
    for x, label in [(2.58, 'local edges'), (4.35, 'lower size'), (6.1, 'shapes / parts'), (7.85, 'decision')]:
        ax.text(x, 1.2, label, ha='center', fontsize=8, color=INK)
    ax.text(5, 3.25, 'Learned representation', ha='center', fontsize=11, color=BLUE, weight='bold')
    ax.annotate('', xy=(7.8, 2.75), xytext=(2.5, 2.75), arrowprops=dict(arrowstyle='->', color=BLUE, linewidth=2, connectionstyle='arc3,rad=-0.18'))
    ax.set_title('Figure 3. How a convolutional neural network builds visual features', fontsize=13, weight='bold', color=INK, pad=8)
    save(fig, 'figure3_cnn_pipeline.png')

def confusion():
    fig, ax = plt.subplots(figsize=(5.2, 4.2))
    vals = np.array([[90, 10], [5, 45]])
    im = ax.imshow(vals, cmap='Blues', vmin=0, vmax=100)
    ax.set_xticks([0, 1], ['Predicted\nacceptable', 'Predicted\ndefective'])
    ax.set_yticks([0, 1], ['Actual\nacceptable', 'Actual\ndefective'])
    for i in range(2):
        for j in range(2): ax.text(j, i, str(vals[i, j]), ha='center', va='center', fontsize=20, weight='bold', color='white' if vals[i,j] > 45 else INK)
    ax.set_title('Figure 4. Inspection-classification confusion matrix', fontsize=12, weight='bold', color=INK, pad=12)
    ax.set_xlabel('Model output'); ax.set_ylabel('Ground truth')
    save(fig, 'figure4_confusion_matrix.png')

if __name__ == '__main__':
    workflow(); dip_stages(); cnn(); confusion()
    print('Figures saved to', OUT)
