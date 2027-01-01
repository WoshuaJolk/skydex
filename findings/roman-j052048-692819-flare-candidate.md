---
id: roman-j052048-692819-flare-candidate
name: "Roman J052048.33-692819.2"
short_description: "Faint star that brightened 3% in 44 minutes, then faded slowly: a possible stellar flare"
claim: "A star of F146 magnitude 19.75 (AB) at 80.201381, -69.471995 brightened by about 3.2% in 44 minutes from 2026-11-30 17:19 UTC and was still fading 2.5 hours later, when the images ended. It is a candidate stellar flare, seen once and in one filter. The star is most likely a yellow giant in the Large Magellanic Cloud."
claim_type: new discovery
kind: stellar-flare
uat:
  - Stellar flares
moving: false
discoverer: "Daniel Murphy (@spulet)"
discovered_date: "2026-12-31"
viewer: data-plot
images:
  cutout: "findings/assets/roman-j052048-692819-flare-candidate/cutout.webp"
  cutout_label: "Roman F146, average of 43 images during the event, 2026-11-30"
  fov_arcsec: 6.05
coords:
  ra_deg: 80.201381
  dec_deg: -69.471995
identifiers: ["LW-F2"]
summary_rows:
  - label: change in brightness
    value: "+3.2%"
  - label: event starts (UTC)
    value: "2026-11-30 17:19"
  - label: rise
    value: "44 min"
  - label: fade to half
    value: "about 151 min"
  - label: magnitude (F146, AB)
    value: "19.75"
  - label: likely star
    value: "yellow giant, about 5,000 to 5,300 K"
  - label: likely distance
    value: "about 160,000 light-years (Large Magellanic Cloud)"
viewer_data:
  plot:
    made_from: {"file": "findings/code/roman-j052048-692819-flare-candidate/lw-f2-brightness.csv", "x": "hours", "y": ["average_of_8", "single_image", "second_method_average_of_8"], "err": "error"}
    mode: "scatter"
    x_label: "Hours since 2026-11-29 23:24 UTC"
    y_label: "Change in brightness (%)"
    series:
      - label: "Average of 8 images"
        style: points
        points:
          [[0.12, 0.273, 0.147], [0.38, -0.014, 0.147], [0.64, 0.135, 0.147], [0.9, -0.099, 0.147], [1.17, 0.001, 0.147], [1.43, 0.282, 0.147], [1.69, 0.088, 0.147], [1.96, 0.088, 0.147],
           [2.22, 0.177, 0.147], [2.48, -0.101, 0.147], [2.74, 0.153, 0.147], [3, 0.015, 0.147], [3.26, -0.048, 0.147], [3.52, -0.089, 0.147], [3.78, -0.094, 0.147], [4.05, 0.07, 0.147],
           [4.31, 0.055, 0.147], [4.57, 0.319, 0.147], [4.84, -0.108, 0.147], [5.1, 0.237, 0.147], [5.36, -0.058, 0.147], [5.63, 0.252, 0.147], [5.89, -0.243, 0.147], [6.15, 0.086, 0.147],
           [6.42, -0.055, 0.147], [6.69, -0.016, 0.147], [6.95, 0.013, 0.147], [7.21, -0.068, 0.147], [7.47, 0.068, 0.147], [7.73, -0.215, 0.147], [8, -0.051, 0.147], [8.26, 0.01, 0.147],
           [8.52, 0.011, 0.147], [8.78, -0.197, 0.147], [9.05, 0.123, 0.147], [9.31, -0.075, 0.147], [9.58, -0.009, 0.147], [9.84, -0.107, 0.147], [10.1, 0.081, 0.147], [10.36, -0.069, 0.147],
           [10.63, -0.272, 0.147], [10.89, -0.133, 0.147], [11.15, -0.089, 0.147], [11.41, -0.01, 0.147], [11.67, 0, 0.147], [11.93, 0.085, 0.147], [12.2, 0.044, 0.147], [12.46, -0.036, 0.147],
           [12.72, -0.125, 0.147], [12.98, -0.097, 0.147], [13.24, -0.271, 0.147], [13.5, 0.098, 0.147], [13.76, -0.245, 0.147], [14.03, 0.03, 0.147], [14.3, -0.138, 0.147], [14.56, 0.139, 0.147],
           [14.82, 0.042, 0.147], [15.08, 0.1, 0.147], [15.34, -0.112, 0.147], [15.61, -0.057, 0.147], [15.87, -0.19, 0.147], [16.13, -0.05, 0.147], [16.39, 0.267, 0.147], [16.65, 0.083, 0.147],
           [16.91, -0.102, 0.147], [17.17, 0.297, 0.147], [17.43, 0.265, 0.147], [17.7, 0.954, 0.147], [17.96, 2.617, 0.147], [18.23, 3.181, 0.147], [18.49, 2.734, 0.147], [18.75, 2.309, 0.147],
           [19.01, 2.344, 0.147], [19.27, 2.214, 0.147], [19.53, 2.209, 0.147], [19.79, 2.072, 0.147], [20.06, 1.973, 0.147], [20.32, 1.727, 0.147], [20.57, 1.84, 0.147], [20.83, 1.468, 0.147],
           [21.08, 1.268, 0.157]]
      - label: "Single images"
        style: points
        points:
          [[0, 0.558], [0.04, -0.135], [0.07, -0.118], [0.1, 0.259], [0.13, 0.286], [0.16, 0.456], [0.2, 0.141], [0.23, 2.573],
           [0.26, 0.368], [0.29, -0.21], [0.32, -0.039], [0.36, -0.061], [0.39, 0.012], [0.42, -0.106], [0.46, 0.779], [0.49, 0.073],
           [0.53, -0.155], [0.56, 0.159], [0.59, 0.242], [0.62, 0.111], [0.66, 0.245], [0.69, 0.279], [0.72, 0.055], [0.76, 0.05],
           [0.79, 0.001], [0.82, -0.095], [0.85, -0.496], [0.89, -0.318], [0.92, -0.196], [0.95, 0.909], [0.99, -0.103], [1.02, 0.201],
           [1.05, 0.417], [1.08, -0.053], [1.12, 0.054], [1.16, 0.174], [1.19, -0.464], [1.22, 0.398], [1.25, -0.486], [1.29, -0.106],
           [1.32, 0.072], [1.35, 13.625], [1.39, 0.023], [1.42, 0.537], [1.45, 0.955], [1.48, -0.085], [1.52, 0.432], [1.55, 0.132],
           [1.58, -0.011], [1.61, 0.143], [1.64, 0.341], [1.68, -0.243], [1.71, 0.579], [1.74, 0.612], [1.77, 0.032], [1.81, -0.462],
           [1.84, -0.469], [1.87, -0.22], [1.9, 0.787], [1.94, -0.04], [1.97, 0.257], [2.01, 0.542], [2.04, 0.004], [2.07, 0.171],
           [2.1, 0.201], [2.14, 0.153], [2.17, -0.093], [2.2, -0.177], [2.23, 0.454], [2.27, 0.025], [2.3, 0.836], [2.33, 0.356],
           [2.36, 0.048], [2.4, -0.289], [2.43, -0.521], [2.46, -0.084], [2.49, -0.118], [2.53, -0.397], [2.56, 0.447], [2.59, 0.034],
           [2.63, 0.076], [2.66, -0.309], [2.69, 0.698], [2.72, 0.224], [2.76, -0.528], [2.79, 0.178], [2.82, 0.294], [2.85, 0.128],
           [2.88, 0.81], [2.92, 0.378], [2.95, -0.286], [2.98, 0.715], [3.02, -0.084], [3.05, -0.316], [3.08, -0.422], [3.12, 0.114],
           [3.15, 0.301], [3.18, -0.052], [3.21, -0.459], [3.24, -0.043], [3.28, 0.067], [3.31, -0.011], [3.34, -0.473], [3.37, -0.257],
           [3.41, 0.16], [3.44, -0.005], [3.47, 0.526], [3.51, -0.272], [3.54, -0.028], [3.57, -0.35], [3.6, -0.455], [3.63, -0.149],
           [3.67, -0.047], [3.7, -0.11], [3.74, -0.077], [3.77, 0.37], [3.8, -0.401], [3.83, 0.275], [3.87, -0.317], [3.9, -0.431],
           [3.93, -0.663], [3.97, 0.069], [4, 0.103], [4.03, 0.071], [4.07, -0.041], [4.1, 0.15], [4.13, 0.3], [4.16, -0.448],
           [4.19, 0.353], [4.23, 0.408], [4.26, -0.394], [4.29, 0.283], [4.32, -0.123], [4.35, 0.028], [4.39, -0.076], [4.42, 0.082],
           [4.45, -0.021], [4.49, 0.431], [4.52, 0.778], [4.55, 0.798], [4.58, 0.181], [4.62, 0.146], [4.65, 0.236], [4.69, 0.401],
           [4.72, 0.407], [4.75, -0.519], [4.79, -0.001], [4.82, 0.09], [4.85, 0.722], [4.89, -0.218], [4.92, -0.214], [4.95, -0.404],
           [4.98, -0.2], [5.02, 0.231], [5.05, 0.339], [5.09, 0.659], [5.12, 0.097], [5.15, 0.715], [5.18, 0.242], [5.22, -0.55],
           [5.25, 0.163], [5.28, 0.123], [5.32, -0.189], [5.35, 0.177], [5.38, -0.341], [5.41, -0.269], [5.44, -0.217], [5.48, 0.074],
           [5.51, 0.716], [5.55, 0.555], [5.58, 0.226], [5.61, 0.409], [5.64, 0.278], [5.68, -0.198], [5.71, -0.403], [5.74, 0.029],
           [5.78, -0.698], [5.81, -0.417], [5.84, -0.395], [5.87, -0.635], [5.91, -0.091], [5.94, 0.316], [5.97, 0.061], [6, 0.014],
           [6.04, 0.662], [6.07, 0.198], [6.1, -0.119], [6.13, 0.89], [6.17, -0.144], [6.2, 0.06], [6.23, -0.201], [6.27, 0.112],
           [6.3, 0.364], [6.34, -0.117], [6.37, 0.208], [6.4, -0.18], [6.44, -0.047], [6.48, -0.063], [6.51, -0.179], [6.54, 0.167],
           [6.57, -0.068], [6.6, -0.196], [6.64, 0.244], [6.67, -0.528], [6.7, 0.036], [6.74, 0.095], [6.77, 0.29], [6.8, -0.277],
           [6.84, 0.084], [6.87, -0.099], [6.9, -0.059], [6.93, 0.354], [6.96, -0.074], [7, -0.407], [7.03, 0.501], [7.06, 0.194],
           [7.09, 0.153], [7.13, -0.033], [7.16, -0.062], [7.19, -0.162], [7.22, 0.217], [7.26, -0.139], [7.29, -1.046], [7.32, -0.073],
           [7.36, 0.037], [7.39, 0.137], [7.42, 0.099], [7.45, 0.873], [7.48, -0.339], [7.52, -0.088], [7.55, -0.406], [7.58, 0.187],
           [7.62, -0.126], [7.65, -0.337], [7.68, -0.342], [7.72, -0.272], [7.75, -0.446], [7.78, 0.21], [7.82, -0.157], [7.85, -0.062],
           [7.88, 0], [7.92, -0.345], [7.95, 0.027], [7.98, 0.444], [8.01, 0.442], [8.04, -0.164], [8.08, -0.102], [8.11, -0.169],
           [8.14, -0.124], [8.17, 0.619], [8.21, -0.403], [8.24, 0.495], [8.27, -0.264], [8.31, -0.041], [8.34, 0.06], [8.37, 0.101],
           [8.41, 0.291], [8.44, -0.463], [8.47, -0.403], [8.5, 0.406], [8.54, 0.261], [8.57, -0.789], [8.6, -0.24], [8.64, 1.463],
           [8.67, -0.396], [8.7, -0.487], [8.73, 0.299], [8.77, -0.198], [8.8, 0.079], [8.83, -0.48], [8.86, -0.195], [8.9, 0.543],
           [8.94, 0.329], [8.97, 0.103], [9, 0.502], [9.03, -0.15], [9.06, 0.143], [9.1, -0.016], [9.13, -0.066], [9.16, 0.484],
           [9.2, -0.246], [9.23, -0.016], [9.26, -0.463], [9.29, 0.395], [9.33, -0.612], [9.36, -0.031], [9.39, 0.754], [9.43, -0.119],
           [9.46, 1.721], [9.5, -0.037], [9.53, -0.021], [9.56, -0.129], [9.6, 0.418], [9.63, 0.003], [9.66, -0.661], [9.69, 0.216],
           [9.73, 0.344], [9.76, 0.435], [9.79, 0.188], [9.82, -0.101], [9.86, -0.635], [9.89, -0.113], [9.92, -0.116], [9.95, -0.754],
           [9.98, 0.251], [10.02, -0.26], [10.05, -0.429], [10.08, 0.613], [10.12, -0.313], [10.15, -0.09], [10.18, 0.446], [10.21, 0.456],
           [10.24, -0.135], [10.28, 0.223], [10.31, 0.006], [10.35, -0.003], [10.38, -0.501], [10.41, 0.559], [10.44, -0.65], [10.48, -0.396],
           [10.51, -0.627], [10.54, -0.164], [10.58, -0.372], [10.61, -0.085], [10.65, -0.327], [10.68, -0.217], [10.71, 0.335], [10.74, -0.807],
           [10.78, -0.408], [10.81, 0.519], [10.84, -0.286], [10.87, -0.171], [10.91, 0.369], [10.94, 0.212], [10.97, -0.627], [11, -0.095],
           [11.04, 0.728], [11.07, -0.176], [11.1, 0.511], [11.13, -0.12], [11.16, 0.143], [11.2, -0.243], [11.23, -0.057], [11.26, -0.312],
           [11.29, -0.382], [11.33, 0.016], [11.36, -0.035], [11.39, -0.041], [11.42, 0.096], [11.46, 0.194], [11.49, -0.209], [11.52, 0.384],
           [11.56, 0.864], [11.59, -0.086], [11.62, -0.245], [11.65, 0.369], [11.69, -0.109], [11.72, 0.247], [11.75, -0.363], [11.79, 0.086],
           [11.82, -0.293], [11.85, 0.116], [11.88, -0.122], [11.92, 0.188], [11.95, 0.053], [11.98, 0.456], [12.01, -0.126], [12.05, 0.803],
           [12.08, -0.226], [12.11, 0.037], [12.15, -0.21], [12.18, 0.189], [12.21, 0.051], [12.25, -0.465], [12.28, 0.25], [12.31, 0.142],
           [12.35, -0.411], [12.38, -0.209], [12.41, 2.199], [12.45, -0.072], [12.48, -0.642], [12.51, 0.111], [12.54, 0], [12.58, 0.143],
           [12.61, 0.101], [12.64, -0.089], [12.68, -0.16], [12.71, -0.47], [12.74, -0.004], [12.77, -0.359], [12.81, -0.201], [12.84, 0.137],
           [12.87, 0.225], [12.9, 0.55], [12.93, -0.154], [12.97, -0.04], [13, -0.002], [13.03, -0.461], [13.06, -0.273], [13.1, -0.329],
           [13.13, -0.408], [13.16, 0.357], [13.19, -0.487], [13.23, -0.249], [13.26, 0.235], [13.29, -0.293], [13.33, 0.224], [13.36, -0.89],
           [13.39, 0.02], [13.42, 0.12], [13.45, 0.597], [13.48, 0.186], [13.52, 0.323], [13.55, 0.075], [13.58, -0.264], [13.62, -0.243],
           [13.65, -0.943], [13.68, -0.016], [13.72, -0.226], [13.75, -0.457], [13.78, 0.004], [13.81, -0.443], [13.85, 1.283], [13.88, -0.263],
           [13.92, -0.053], [13.95, -1.091], [13.98, -0.516], [14.02, 0.382], [14.05, 0.368], [14.08, 0.027], [14.12, 0.437], [14.16, 0.032],
           [14.19, -0.43], [14.22, -0.052], [14.25, 0.079], [14.28, -0.139], [14.32, -0.136], [14.35, -0.409], [14.38, -0.19], [14.42, -0.104],
           [14.45, -0.076], [14.48, 0.06], [14.51, 0.492], [14.55, 0.136], [14.58, 0.084], [14.61, 0.262], [14.64, 0.142], [14.67, 0.454],
           [14.71, 0.252], [14.74, -0.189], [14.77, -0.246], [14.81, 0.176], [14.84, -0.093], [14.87, 0.262], [14.9, -0.113], [14.94, 0.281],
           [14.97, 0.218], [15, -0.187], [15.03, -0.157], [15.07, 0.018], [15.1, 0.212], [15.13, -0.191], [15.16, 0.181], [15.2, 0.422],
           [15.23, 0.665], [15.26, -0.304], [15.29, 0.11], [15.33, -0.84], [15.36, -0.123], [15.39, -0.1], [15.43, 0.628], [15.46, -0.147],
           [15.49, -0.306], [15.53, 0.07], [15.56, 0.2], [15.59, -0.183], [15.62, 0.654], [15.65, -0.264], [15.69, 0.184], [15.72, -0.306],
           [15.75, 0.091], [15.79, -0.125], [15.82, -0.448], [15.85, -0.255], [15.88, -0.573], [15.92, 0.158], [15.95, -0.255], [15.98, 0.326],
           [16.01, 0.255], [16.05, -0.238], [16.08, -0.123], [16.11, 0.024], [16.14, -0.269], [16.17, -0.2], [16.21, 0.309], [16.24, 0.201],
           [16.27, 0.257], [16.31, 0.313], [16.34, 0.277], [16.37, 0.138], [16.4, 0.181], [16.44, 0.511], [16.47, -0.539], [16.51, 1.726],
           [16.54, 0.264], [16.57, -0.344], [16.6, 0.019], [16.63, -0.562], [16.67, -0.537], [16.7, 0.175], [16.73, 0.146], [16.76, 0.581],
           [16.8, 0.238], [16.83, -0.099], [16.86, 0.268], [16.9, -0.278], [16.93, -0.161], [16.96, -0.105], [16.99, 0.176], [17.03, -0.46],
           [17.06, 0.351], [17.09, -0.024], [17.12, -0.22], [17.16, 0.728], [17.19, 0.243], [17.22, 0.487], [17.26, 0.196], [17.29, 0.39],
           [17.32, 0.585], [17.35, -0.46], [17.39, 0.057], [17.42, 0.731], [17.45, 0.261], [17.48, 0.378], [17.51, 0.08], [17.55, 0.269],
           [17.58, 0.866], [17.61, 1.24], [17.65, 0.432], [17.68, 0.434], [17.71, 1.098], [17.74, 0.811], [17.78, 1.439], [17.81, 1.042],
           [17.84, 1.669], [17.88, 1.631], [17.91, 2.555], [17.95, 2.679], [17.98, 2.846], [18.01, 2.034], [18.04, 3.044], [18.08, 3.041],
           [18.11, 3.416], [18.14, 3.871], [18.18, 3.371], [18.21, 2.882], [18.24, 3.528], [18.28, 2.562], [18.31, 2.99], [18.34, 2.159],
           [18.38, 3.229], [18.41, 2.429], [18.44, 2.858], [18.48, 2.821], [18.51, 2.54], [18.54, 2.682], [18.57, 2.786], [18.61, 2.159],
           [18.64, 2.534], [18.67, 2.29], [18.71, 2.075], [18.74, 2.693], [18.77, 2.27], [18.8, 2.35], [18.83, 2.29], [18.87, 2.328],
           [18.9, 1.81], [18.93, 2.6], [18.96, 2.061], [19, 2.397], [19.03, 2.474], [19.06, 2.291], [19.09, 2.164], [19.12, 2.886],
           [19.16, 1.894], [19.19, 2.58], [19.22, 2.262], [19.26, 2.508], [19.29, 2.166], [19.32, 2.044], [19.35, 2.757], [19.39, 2.14],
           [19.42, 2.124], [19.45, 2.795], [19.48, 2.684], [19.52, 1.575], [19.55, 2.293], [19.58, 2.041], [19.62, 2.34], [19.65, 1.862],
           [19.68, 2.351], [19.71, 1.674], [19.75, 2.563], [19.78, 2.082], [19.81, 1.855], [19.84, 2.361], [19.87, 1.989], [19.91, 2.062],
           [19.94, 2.333], [19.97, 2.57], [20.01, 2.04], [20.04, 1.471], [20.07, 1.977], [20.1, 1.329], [20.14, 1.969], [20.17, 1.638],
           [20.2, 2.231], [20.23, 1.597], [20.27, 2.44], [20.3, 1.904], [20.33, 1.857], [20.36, 1.076], [20.4, 1.113], [20.43, 1.451],
           [20.46, 1.977], [20.49, 2.255], [20.52, 2.093], [20.56, 1.755], [20.59, 1.454], [20.62, 1.64], [20.66, 1.361], [20.69, 1.926],
           [20.72, 1.651], [20.75, 1.637], [20.78, 0.885], [20.82, 1.214], [20.85, 2.364], [20.88, 1.577], [20.92, 1.36], [20.95, 1.317],
           [20.98, 1.268], [21.01, 1.39], [21.05, 1.017], [21.08, 1.376], [21.11, 0.836], [21.14, 1.191], [21.17, 1.433]]
      - label: "Roman project's own measurement, average of 8"
        style: points
        points:
          [[0.12, 0.215], [0.38, 0.031], [0.64, 0.551], [0.9, -0.221], [1.17, -0.186], [1.43, 0.211], [1.69, -0.015], [1.96, 0.036],
           [2.22, 0.204], [2.48, -0.154], [2.74, -0.015], [3, -0.194], [3.26, 0.08], [3.52, -0.218], [3.78, -0.043], [4.05, 0.065],
           [4.31, 0.032], [4.57, 0.552], [4.84, 0.022], [5.1, 0.117], [5.36, 0.24], [5.63, 0.228], [5.89, -0.522], [6.15, 0.235],
           [6.42, 0.018], [6.69, -0.105], [6.95, -0.243], [7.21, 0.06], [7.47, 0.002], [7.73, -0.294], [8, -0.03], [8.26, -0.046],
           [8.52, 0.062], [8.78, -0.257], [9.05, 0.043], [9.31, 0.184], [9.58, 0.144], [9.84, -0.069], [10.1, 0.202], [10.36, -0.208],
           [10.63, -0.322], [10.89, 0.044], [11.15, -0.103], [11.41, 0.057], [11.67, 0.002], [11.93, 0.061], [12.2, -0.178], [12.46, -0.092],
           [12.72, -0.07], [12.98, -0.131], [13.24, -0.125], [13.5, 0.182], [13.76, -0.266], [14.03, 0.129], [14.3, -0.285], [14.56, 0.293],
           [14.82, 0.1], [15.08, -0.141], [15.34, -0.3], [15.61, 0.04], [15.87, -0.165], [16.13, -0.141], [16.39, 0.191], [16.65, -0.107],
           [16.91, -0.016], [17.17, 0.486], [17.43, 0.397], [17.7, 0.973], [17.96, 2.655], [18.23, 3.17], [18.49, 3.234], [18.75, 2.477],
           [19.01, 2.535], [19.27, 2.129], [19.53, 2.309], [19.79, 1.964], [20.06, 1.858], [20.32, 2.011], [20.57, 1.869], [20.83, 1.626],
           [21.08, 1.191]]
reproduce:
  command: null
  files:
    - path: findings/code/roman-j052048-692819-flare-candidate/lw-f2-brightness.csv
      label: The numbers in the chart
  repo: "https://github.com/spulet/roman-flares-2026"
  data_inputs: "Public Roman images, program 1018, field 3, detector WFI02, F146, 2026-11-29 23:24 to 2026-11-30 20:34 UTC. Colors: Roman programs 1006 and 1041 (eight filters) and the Hubble Source Catalog v3 (2003-08-23). Every image is named in the Zenodo package, https://doi.org/10.5281/zenodo.25856453"
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope, programs 1018, 1006 and 1041; Hubble Space Telescope (2003)"
  measured_by: "planetsearch, checked with photutils (code on GitHub and Zenodo)"
  found_by: "a search directed by Daniel Murphy"
data:
  survey: "Roman Space Telescope, Wide Field Instrument, F146"
  release: "public archive (stpubdata), as of 2026-12-31"
  usage_rules: "public"
known_check:
  date: "2026-12-31"
  sources: ["Gaia DR3", "NASA Exoplanet Archive", "NED", "SIMBAD", "Skydex", "AAVSO VSX"]
  result: "No variable star, flare or other known object matched in any of them. The nearest Gaia DR3 star is 1.91 arcsec away and the nearest position in Skydex is 3.2 arcsec away, both different stars."
reported_to: "not yet"
---

## Plain-language summary
A faint star toward the Large Magellanic Cloud brightened by about 3% and then slowly faded, the way stars do when they flare. The Roman Space Telescope happened to be taking a picture of it every 2 minutes.

## Introduction
The 21-hour watch of November 29-30, 2026 is one of the first long, fast sets of public Roman images, and it can show small flares on stars too faint for most flare surveys. An earlier search of the same images, by @pmcao, Anna Cao and Alex Cao (`roman-commissioning-stellar-flare-candidates`), lists seven events from this watch. This star is not among them.

## Methods
Light in two circle sizes was measured in 648 public F146 images, camera patterns shared by steady stars were removed, and each star was searched for a rise followed by a slow fade. The same search run backward in time gave 1 long find against 7 forward, and that one was a camera fault. The images were checked for faulty pixels and for light from a neighbor. For the type of star, its brightness was read from the Roman project's own star lists in eight filters and from the Hubble Source Catalog, and its position in 2003 was compared with 2026. Analysis and writing were done with Super Intelligence (SI) assistance.

## Results
The star rose 3.2% in 44 minutes and took about 151 minutes to fall to half that height. The light fitted by the Roman project's own program, from the same images and compared with steady neighbors, shows the same change over the event (2.08 +- 0.08%, against 2.07 +- 0.05% here). A separate measurement with photutils, from the untouched archive images and with its own alignment and comparison stars, gives 2.15 +- 0.09% in a 2-pixel circle and 2.06 +- 0.10% in a 3-pixel circle. All three use the same images, so they check the measuring, not the camera. In the first two, a flare shape fits much better than a wave of any period from 1 to 83 hours. The extra light sits 11 +- 7 thousandths of an arcsecond from the star. One single image, 1.4 hours in, reads 13.6% bright and is not part of the event. The Roman processing flagged a sudden jump in two pixels on the star in that image, the usual sign of a cosmic ray, and the light fitted by the Roman project changed by only about 1%.

In the Hubble images of 2003 the star has V 20.59 and V-I 0.93 (Vega). Giants of the Large Magellanic Cloud at the same brightness have V-I 0.95, with a spread of 0.04. Against its neighbors it moved 0.44 thousandths of an arcsecond a year over 23 years, where single stars scatter by about 0.18 in each direction. Most nearer stars would have moved further. If it is in that galaxy, it is about 5,000 to 5,300 K, 5 to 6 times as wide as the Sun and 20 times as bright. These are rough values that assume a typical amount of dust.

## Discussion
The watch ended before the star was back to normal, so the full fade was not seen, and a slow or irregular variable star is not fully ruled out. Roman also watched this star for 6.9 hours on November 17, 2026 (216 images), and it was steady: the middle values of each 8 images scatter by 0.29%, against 0.39% for similar neighbors, and the highest was 0.41% up. So no second flare was seen, and a variable star that repeats within a few hours is less likely. One that repeats every few days could still have been missed. At the distance of the Large Magellanic Cloud, the extra light up to the last image is about 6 x 10^36 erg in this filter alone, thousands of times the largest flares recorded on the Sun. That would be a very powerful flare, and giants rarely flare: one study confirmed flares on only about 0.3% of the giants observed by the Kepler space telescope (doi.org/10.1051/0004-6361/202039674). So another kind of brightening, or a flare on an unseen star in the same spot, should be kept in mind. The distance rests on color, brightness and small movement. No distance or speed has been measured, and what the star is made of is unknown.

Two more limits apply. The watch used one filter, so there is no second color to show whether the extra light was bluer than the star, as flares usually are. And the star was picked from about 1.79 million star records, so some chance finds are expected; the backward search is reassuring, but its numbers are small.

Six other events from this search were posted earlier by others and are credited in the Zenodo package (doi.org/10.5281/zenodo.25856453). A spectrum or a second event would help most.

## Corrections
- 2027-01-01: The F146 magnitude was corrected from 20.13 to 19.75. The first value counted only the light inside a small circle. The percent change, times and position are unchanged. The likely type of star and distance were added, and the discussion now covers how much energy the event would need.
- 2027-01-01: Added the watch of November 17, 2026, in which the star was steady. Nothing else was changed.
- 2027-01-01: Added more limits to the discussion: how rarely giants flare, the single filter, the unmeasured distance, the short check for repeats, and the number of stars searched. No measurement was changed.
