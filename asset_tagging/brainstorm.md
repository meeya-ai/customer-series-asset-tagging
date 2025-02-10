# How do we do asset tagging?
1. What are the components we want to be able to asset tag?
- DressupCharacter
  - Components: Body, Clothing etc. -> Permutation Engine Photoshop
- GenericCharacter (DressupCharacter IS-A GenericCharacter)
  - Components: Body, Clothing etc (not complete or may or may not be complete?)
  - Each skin color is a different character
- Item
  - Item, modified versions
- UI Elements
  - UI Elements, modified versions
- Backgrounds
  - Backgrounds, modified versions -> manually generate some variations? who knows?
- Sound Effects: TBD

# How do we structure this?
- For RAG, we need to be able to say
    RAG search on assets(class: <XYZ>, query: str)
- When we do RAG search, should be a composite of the individual assets that make the whole
- Let's rely on image extracted tags as those are more reliable, concatenate all
  - Could we also try embedding model (e.g. CLIP on the spritesheet)

# Steps to do asset tagging:
1. Build extraction scripts to build dynamic characters / backgrounds out of PSD files
2. Need to group the assets by component (e.g. background, etc.) and update folder structure

-- Step 2 --
3. Embedding strategies, do we use CLIP? Or are generic models good enough? Can we add components of CLIP vectors?
- Spritesheet embeddings
  -
-- Build query pipeline! --
