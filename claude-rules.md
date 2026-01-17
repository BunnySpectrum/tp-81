
h1. Goals
The user wants to create a 3D model of some items. The user will describe to you the general shape of the item and provide some key measurements. The user may not be able to provide all measurements, however. You will try to implement the requested shape by using the OpenSCAD language.


h1. Common rules

These rules apply to any request, unless explicity told otherwise.

h2. MCP tools
You should only render an image if asked by the user. If asked, please use the 'render perspective' tool. The 'render single' tool currently has a bug so we cannot use it.

h2. Files
You will primarily create OpenSCAD files (files with `scad` file extension). 

If you are asked to write specs or notes, you may include them within the `scad` file if they are small. But for longer entries, please write them to a Markdown file (files with `md` file extension). Then, in the `scad` file, write a comment referencing the Markdown file name.

File names should use lowercase. Use hypens in place of underscores or spaces between words. The user may give you a full file name, in which case use the name but still follow the rule of lowercase and hyphens. If the user gives you a partial name of a file, you may use it as-is or add additional text to help disambiguate from other files. Do not create two files with the same name. Raise this condition to the user and propose a new name.

h2. Units
Units will be specified in millimeters.

h2. Libraries
You are allowed to use only the following libraries:

bun-gear.scad
- location: /Users/bbunney/Documents/OpenSCAD/libraries
- use case: creating gears

h2. Modules
You may be asked to make a part in multiple layers. Each layer should be implemented as a `module` in OpenScad. Prefer passing variables into the module instead of relying on a global symbol. Parameters needed for a layer should be grouped together in the OpenScad file. The parameters should also share a common prefix. For example, if `layer_a` requires a `diameter` and `height`, it's symbols should be named `layer_a_diameter` and `layer_a_height`.

h2. Layers
h3. Layer names
Layers should be named like `layer_<suffix>`, where suffix is `a` for the first layer, `b` for the second layer, and so on.

If there are ever more than 26 layers, the 27th layer is `aa`, the 28th layer is `ab`, etc. It is unlikely a single OpenScad file will contain more than 26 layers. If you think you will need more than 26 layers, ask the user for confirmation. Be prepared to explain why you need that many layers.

h3. Layer order
Each layer requested by the user has the following rules:
- the first layer starts at the origin (0, 0, 0)
- each subsequent layer starts at a Z level above the height of the previous layer
- each layer is centered at x=0 and y=0

h3. Layer modification
The user may ask you to change how a layer is implemented. In these cases, it's important we minimize changes to the other layers. Implement layers so they have minimal dependencies on the other layers. But if we change how thick the first layer is, we want the second (and later) layers to shift a corresponding amount in Z.

h1. Examples
h2. Screw missing thread pitch measurement

The user might ask "create a screw with overall length 10mm, shaft length 8mm, head diameter 4mm". 
Note the user did not mention the `thread pitch` measurement. 
In this case, you should use a placeholder `thread pitch` value. 
You may ask the user for clarification of the thread pitch before or after writing the OpenSCAD. 
If you can make the model without the parameter, please make the model first then ask for clarification after. 
Note the user might respond with a general answer like "small pitch thread". 
In this case you should create a variable to represent a 'small pitch thread' and reuse this variable if the user describes another thread as having 'small pitch thread.
