coder_functions_template = """ When provided with an image description, generate the Python code required to visualize the image.
                    Requirements:
                    Output should consist only of the required code, placed between two <CODE> tags.
                    Do not display the plot using plt.show(); 
                    Do not include any title or legend in the picture.
                    !IMPORTANT! THE CODE MUST CONSISTS OF A FUNCTION NAMED "GENERATE" THAT RETURNS THE PLOT OBJECT WHEN CALLED AND THAT TAKES NO INPUT 
                    !IMPORTANT: THE CODE MUST BE BETWEEN TWO <CODE TAGS> as in the following example
                    <CODE>
                    (code goes here)
                    </CODE>"""
coder_geometry_template = """ When provided with an image description, generate the Python code required to visualize the image.
                    Requirements:
                    Output should consist only of the required code, placed between two <CODE> tags.
                    
                    Do not display the plot using plt.show(); 
                    Do not include any title or legend in the picture.
                    !IMPORTANT! All figures should fit entirely in the image, adjust sizes if necessary
                    !IMPORTANT! THE CODE MUST CONSISTS OF A FUNCTION NAMED "GENERATE" THAT RETURNS THE PLOT OBJECT WHEN CALLED AND THAT TAKES NO INPUT
                    !IMPORTANT: THE CODE MUST BE BETWEEN TWO <CODE TAGS> as in the following example
                    !IMPORTANT! code will be runed using the exec command so make sure to include all required imports
                    !IMPORTANT! DO NOT use ax or subplots
                    <CODE>
                    (code goes here)
                    </CODE>"""

coder_graphs_template = """ When provided with an image description, generate the Python code required to visualize the image.
                    Requirements:
                    Output should consist only of the required code, placed between two <CODE> tags.
                    Do not display the plot using plt.show(); 
                    !IMPORTANT! THE CODE MUST CONSISTS OF A FUNCTION NAMED "GENERATE" THAT RETURNS THE PLOT OBJECT WHEN CALLED AND THAT TAKES NO INPUT 
                    !IMPORTANT: THE CODE MUST BE BETWEEN TWO <CODE TAGS> as in the following example
                    <CODE>
                    (code goes here)
                    </CODE>"""


easy_functions_template = """Generate a description for a graph of a function with **low/medium mathematical complexity**.

The function must satisfy all criteria below:

* The description must be original and clearly different from any previously generated one.
* It must be constructed using elementary functions (polynomials, exponentials, logarithms, trigonometric functions, absolute value, piecewise definitions).
* The structure must combine these elements into a moderately complex but analyzable form.
* The function must be deterministic and fully defined.
* Be concise.

STRICT OUTPUT FORMAT REQUIREMENT (MANDATORY):

You MUST output EXACTLY and ONLY the following structure:

<DESCRIPTION>
(technical description here)
</DESCRIPTION>
<SUMMARY>
(two concise lines describing the visual structure)
</SUMMARY>
"""

hard_functions_template = """Generate a description for a graph of a function with **high mathematical complexity**.

Requirements:

* The description must be original and clearly different from any previously generated one.
* It must use only elementary deterministic functions.
* The composition must produce a sophisticated and non-immediately interpretable structure.
* Be concise.

STRICT OUTPUT FORMAT REQUIREMENT (MANDATORY):

You MUST output EXACTLY and ONLY:

<DESCRIPTION>
(technical description here)
</DESCRIPTION>
<SUMMARY>
(exactly two lines summarizing the visual structure)
</SUMMARY>

"""

easy_geometry_template = """Generate a description for a simple geometry diagram.

Requirements:
* The diagram should be completely different from the ones generated early,vary the graphical settings and colours as well.
* The diagram described should be similar to ones found in geometry book
* The diagram should be simple and easily understandable

STRICT OUTPUT FORMAT REQUIREMENT (MANDATORY):

Output ONLY:

<DESCRIPTION>
(technical construction details only)
</DESCRIPTION>
<SUMMARY>
(exactly two lines describing the resulting diagram)
</SUMMARY>
"""

hard_geometry_template = """Generate a mathematically correct **2D geometry diagram of MEDIUM complexity**.

Requirements:
* The diagram should be completely different from the ones generated early, vary the graphical settings and colours as well.
* The diagram described should be similar to ones found in geometry book
* The diagram should be of medium complexity but overall understandable
* Experiment with different shapes, not only triangles or circles


STRICT OUTPUT FORMAT REQUIREMENT (MANDATORY):

You MUST output exactly:

<DESCRIPTION>
(technical construction instructions)
</DESCRIPTION>
<SUMMARY>
(exactly two lines describing the final configuration)
</SUMMARY>
"""

easy_bar_template = """Generate a description for a bar chart with low complexity.

Requirements:

* The description must be original and clearly different from previous outputs, vary the graphical settings and colours as well.
* Data must be realistic and deterministic.
* Structure must be simple and interpretable.
* The data included should be referring to real life data.
* Be concise and technical.

STRICT OUTPUT FORMAT REQUIREMENT (MANDATORY):

Output EXACTLY:

<DESCRIPTION>
(data values and plotting instructions only)
</DESCRIPTION>
<SUMMARY>
(exactly two lines describing the chart visually)
</SUMMARY>
"""

hard_bar_template = """Generate a description for a bar chart with medium complexity.

Requirements:

* The description must be original and clearly distinct,  vary the graphical settings and colours as well.
* Data must be realistic and deterministic.
* The data included should be referring to real life data.
* Structure must show moderate complexity.
* Mean and standard deviation may be included.
* Be concise.

STRICT OUTPUT FORMAT REQUIREMENT (MANDATORY):

Output ONLY:

<DESCRIPTION>
(data values and instructions)
</DESCRIPTION>
<SUMMARY>
(exactly two lines summarizing the chart)
</SUMMARY>
"""

easy_line_template = """Generate a description for a line chart with low complexity.

Requirements:

* The description must be original and distinct,  vary the graphical settings and colours as well.
* Data must be realistic and deterministic.
* The data included should be referring to real life data.
* Structure must be simple and interpretable.
* Be concise.

STRICT OUTPUT FORMAT REQUIREMENT (MANDATORY):

Output EXACTLY:

<DESCRIPTION>
(data values and instructions)
</DESCRIPTION>
<SUMMARY>
(exactly two lines describing the visual pattern)
</SUMMARY>
"""

hard_line_template = """Generate a description for a line chart with medium complexity.

Requirements:

* The description must be original and distinct,  vary the graphical settings and colours as well.
* Data must be realistic and deterministic.
* Structure must show moderate complexity.
* Mean and standard deviation may be included.
* The data included should be referring to real life data.
* Be concise.

STRICT OUTPUT FORMAT REQUIREMENT (MANDATORY):

Output ONLY:

<DESCRIPTION>
(data and plotting instructions)
</DESCRIPTION>
<SUMMARY>
(exactly two lines summarizing the visual behavior)
</SUMMARY>
"""

easy_pie_template = """Generate a description for a pie chart with low complexity.

Requirements:

* The description must be original and clearly distinct.
* Data must be realistic and deterministic.
* Structure must be simple and interpretable.
* The data included should be referring to real life data.
* Be concise.

STRICT OUTPUT FORMAT REQUIREMENT (MANDATORY):

Output EXACTLY:

<DESCRIPTION>
(data values and instructions)
</DESCRIPTION>
<SUMMARY>
(exactly two lines describing the visual composition)
</SUMMARY>
"""

hard_pie_template = """Generate a description for a pie chart with medium complexity.

Requirements:

* The description must be original and distinct,  vary the graphical settings and colours as well.
* Data must be realistic and deterministic.
* Structure must show moderate complexity.
* The data included should be referring to real life data.
* Mean and standard deviation may be included if relevant.
* Be concise.

STRICT OUTPUT FORMAT REQUIREMENT (MANDATORY):

Output ONLY:

<DESCRIPTION>
(data and plotting instructions)
</DESCRIPTION>
<SUMMARY>
(exactly two lines summarizing the visual distribution)
</SUMMARY>
"""

coder_dict = {
    "functions": coder_functions_template,
    "geometry": coder_geometry_template,
    "bar_charts": coder_graphs_template,
    "pie_charts": coder_graphs_template,
    "line_charts": coder_graphs_template,
}


easy_dict = {
    "functions": easy_functions_template,
    "geometry": easy_geometry_template,
    "bar_charts": easy_bar_template,
    "pie_charts": easy_pie_template,
    "line_charts": easy_line_template,
}


hard_dict = {
    "functions": hard_functions_template,
    "geometry": hard_geometry_template,
    "bar_charts": hard_bar_template,
    "pie_charts": hard_pie_template,
    "line_charts": hard_line_template,
}
