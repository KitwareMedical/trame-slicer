# CHANGELOG

<!-- version list -->

## v2.1.2 (2026-12-21)

### Bug Fixes

- **multi-touch**: Fix multi-touch interaction
  ([`77460e8`](https://github.com/KitwareMedical/trame-slicer/commit/77460e8f959cb1e0f11721944ff6bb845e36b3e0))


## v2.1.1 (2026-12-03)

### Bug Fixes

- **node_proxy**: Fix node storage in dataclass proxy
  ([`e21c64d`](https://github.com/KitwareMedical/trame-slicer/commit/e21c64d73f1d011c3bd9f46c4c4658353d21032d))


## v2.1.0 (2026-11-21)

### Bug Fixes

- **colors**: Fix default color loading
  ([`94a57be`](https://github.com/KitwareMedical/trame-slicer/commit/94a57be940143977da933fc80ed07943ac9b7d31))

- **deps**: Install turbo-jpeg by default
  ([`6da4960`](https://github.com/KitwareMedical/trame-slicer/commit/6da4960847a71ab3591e966c9960bf246caf98d1))

### Features

- **docker**: Update docker image to use turbo-jpeg and documentation
  ([`d29a7a0`](https://github.com/KitwareMedical/trame-slicer/commit/d29a7a0caa73b9142502c965152aa5ebf7c67cd7))


## v2.0.0 (2026-10-24)

### Bug Fixes

- Make vtk-streaming an optional dependencies
  ([`3f3398f`](https://github.com/KitwareMedical/trame-slicer/commit/3f3398f395f98a9795316ad40055fc5f74d93e2f))

- **app**: Move chunk loader to the serve folder
  ([`7ce72b6`](https://github.com/KitwareMedical/trame-slicer/commit/7ce72b6f56e5a0cf8170328355778a5ae6cd96cc))

- **examples**: Fix sizeObserver import in plotly example
  ([`3988cb0`](https://github.com/KitwareMedical/trame-slicer/commit/3988cb0cbbd091a947b85337a999a3f0ff310158))

- **VolumePropertyLogic**: Watch state value of volume_crop_active
  ([`4fe02a5`](https://github.com/KitwareMedical/trame-slicer/commit/4fe02a53beb52a1e952e47f47214a049c90753b2))

### Chores

- Update pre-commit to lint all repository
  ([`9c567df`](https://github.com/KitwareMedical/trame-slicer/commit/9c567df62a2a4c8ededdf918cf9ba4b2dad8c971))

- **deps**: Bump codecov/codecov-action in the actions group
  ([`4a2aad7`](https://github.com/KitwareMedical/trame-slicer/commit/4a2aad7b174f33c90b3a00f42e612ee422ade233))

- **deps**: Bump python-semantic-release/python-semantic-release
  ([`6d3731a`](https://github.com/KitwareMedical/trame-slicer/commit/6d3731a72679dfdc9ceb0c87b8b6cb07992a7223))

### Documentation

- Update download badge url
  ([`8f4954d`](https://github.com/KitwareMedical/trame-slicer/commit/8f4954d9b851604ca85346449161aaa7232aaed2))

- **segmentation**: Add editor sequence diagrams and threshold example
  ([`02b0359`](https://github.com/KitwareMedical/trame-slicer/commit/02b03591cd70c41e4067a35d2562a429635865a3))

### Features

- Add support for the react client
  ([`2ab4f6e`](https://github.com/KitwareMedical/trame-slicer/commit/2ab4f6edd861c90b189841ed54f476ebbecac22b))

- Update trame-slicer to layer-dm 2.0
  ([`a3b06bf`](https://github.com/KitwareMedical/trame-slicer/commit/a3b06bf69c322304e29bfa484e78e3f4691e86fb))

- **app**: Add about dialog
  ([`4a3aa4a`](https://github.com/KitwareMedical/trame-slicer/commit/4a3aa4a676bb5b3ee5a4a54639a75df1e3206f9d))


## v1.12.3 (2026-09-03)

### Bug Fixes

- **volumes_reader**: Add method to check DCM spacing
  ([`93786d2`](https://github.com/KitwareMedical/trame-slicer/commit/93786d2c9a33dbf34c37d488dacb9288869b5109))

- **volumes_reader**: Allow reading ill formed DCM
  ([`0c200cf`](https://github.com/KitwareMedical/trame-slicer/commit/0c200cfeee30015f4a79721a5c9ac934c2b8b29c))

### Testing

- Fix occasional sync test failures
  ([`0f3d956`](https://github.com/KitwareMedical/trame-slicer/commit/0f3d9562413f94ddce59c2a341055d8d76fc1705))


## v1.12.2 (2026-09-03)

### Bug Fixes

- **rca_view_factory**: Fix rca encoder detection
  ([`bd67431`](https://github.com/KitwareMedical/trame-slicer/commit/bd674312ad8cf2b39cb28fd2b32a6e094dd11e75))


## v1.12.1 (2026-09-03)

### Bug Fixes

- **rca_view_factory**: Restore default turbo jpeg encoder
  ([`1b9091f`](https://github.com/KitwareMedical/trame-slicer/commit/1b9091f4dc5cbe13f0ad3c63f5e6af85450ebf0e))

### Chores

- **deps**: Bump python-semantic-release/python-semantic-release
  ([`5ecd5f9`](https://github.com/KitwareMedical/trame-slicer/commit/5ecd5f91a0a274029ca0c62bf74bc4d904c0fabf))


## v1.12.0 (2026-09-02)

### Bug Fixes

- Do not pass state var as trigger arguments
  ([`38ee532`](https://github.com/KitwareMedical/trame-slicer/commit/38ee53274192fc5e93d983b34dcd7793acc8afa6))

- Expose missing classes
  ([`6c2433e`](https://github.com/KitwareMedical/trame-slicer/commit/6c2433e17b4e9834355ae198737b2c03a3c20881))

- **app**: Fix file chunking
  ([`8da763c`](https://github.com/KitwareMedical/trame-slicer/commit/8da763c3294b35e725d1b3c9e3a28d4b9dbfdb82))

- **brush**: Refresh brush parameters only when needed
  ([`660e68d`](https://github.com/KitwareMedical/trame-slicer/commit/660e68da40b6c081ee11321ff09b561756183795))

- **mpr**: Fix occasional mpr handles occulting
  ([`4938ea5`](https://github.com/KitwareMedical/trame-slicer/commit/4938ea5f8f68f04b9865e39050591d26ea67708b))

- **seg**: Prevent occasional layer offset issues when using the brush tool
  ([`87556e4`](https://github.com/KitwareMedical/trame-slicer/commit/87556e49ff683a1e5f190066b520c001c40c6771))

- **slice_view**: Fix slice view synchronization logic
  ([`a869951`](https://github.com/KitwareMedical/trame-slicer/commit/a8699517a43852fd44593f651611d761b98f39f9))

- **ui**: Make load volume buttons customizable
  ([`1b414d8`](https://github.com/KitwareMedical/trame-slicer/commit/1b414d80ad5b4cf954194227482ea1bfef6b6826))

- **volume intensity range mask**: Better ui and disable settings when mask is disabled
  ([`75b82ee`](https://github.com/KitwareMedical/trame-slicer/commit/75b82ee0f11e703bf9ca8382f7d936aa24a2b00b))

- **volumes_reader**: Fix loading of non regular DICOM
  ([`0eaf56f`](https://github.com/KitwareMedical/trame-slicer/commit/0eaf56f092a69b8f1d50889e8116a2d9196e64ca))

### Chores

- **deps**: Bump actions/checkout from 6 to 7 in the actions group
  ([`656837b`](https://github.com/KitwareMedical/trame-slicer/commit/656837badcc033fd82727d793587010f09f73d36))

- **deps**: Bump actions/setup-python from 6 to 7 in the actions group
  ([`33608b0`](https://github.com/KitwareMedical/trame-slicer/commit/33608b05851389cb86b6bd44769fa60db052f3ef))

- **deps**: Bump codecov/codecov-action in the actions group
  ([`fd04889`](https://github.com/KitwareMedical/trame-slicer/commit/fd048899d1fc9be8f2adef55d3a9c4eed841a9d3))

- **deps**: Bump python-semantic-release/python-semantic-release
  ([`7cdc89e`](https://github.com/KitwareMedical/trame-slicer/commit/7cdc89efcaa82d43bfe0ab2ec1754728fb0345d7))

### Code Style

- Remove useless scrollbar
  ([`96722f1`](https://github.com/KitwareMedical/trame-slicer/commit/96722f1ca9e1c02f6c55762cd2bbcdc1365c4c5e))

### Continuous Integration

- Add dependabot file
  ([`086fef2`](https://github.com/KitwareMedical/trame-slicer/commit/086fef238d197e916ecc56fb7ea3b66017933b7a))

### Documentation

- Add a Dockerfile
  ([`c2e3640`](https://github.com/KitwareMedical/trame-slicer/commit/c2e3640f0a4e6cd77fe08cf46861dec8329e07a7))

- **README**: Update features section
  ([`6f00f7d`](https://github.com/KitwareMedical/trame-slicer/commit/6f00f7da484a3f9f01e58ae7a646a13ef239648e))

### Features

- Load files in chunks
  ([`456c32b`](https://github.com/KitwareMedical/trame-slicer/commit/456c32ba6fb338feee0b36f38beebf622bef9840))

- **trame-rca**: Update to vtk-streaming
  ([`f5d6dc9`](https://github.com/KitwareMedical/trame-slicer/commit/f5d6dc94346dd18c3f55a11d4b07c66b72f742a2))

### Testing

- Investigate performances
  ([`9974e56`](https://github.com/KitwareMedical/trame-slicer/commit/9974e56c0917886f88c531f8b71c91975dacae7a))


## v1.11.0 (2026-05-21)

### Bug Fixes

- **imports**: Remove imports to slicer_core
  ([`b0dc0eb`](https://github.com/KitwareMedical/trame-slicer/commit/b0dc0ebd897790ff6ee6997cf2dab9141af92311))

- **segmentation**: Fix bug where effect parameter node could be None
  ([`da9cdcf`](https://github.com/KitwareMedical/trame-slicer/commit/da9cdcfa545ba58b2fc059847d89dbda567335c9))

### Documentation

- Update documentation
  ([`0e825b2`](https://github.com/KitwareMedical/trame-slicer/commit/0e825b236cecdb0a98998bcc14957ebb7b337c74))

- **medical example**: Change segment editor scroll style
  ([`68356ad`](https://github.com/KitwareMedical/trame-slicer/commit/68356adef233e85709c3bec1330a77265cea9a8b))

### Features

- **apps**: Add download scene button
  ([`de02bea`](https://github.com/KitwareMedical/trame-slicer/commit/de02bea4849cd1dfa43b502fd2058c243f57e227))

- **apps**: Promote examples to first class applications
  ([`8ecc4a4`](https://github.com/KitwareMedical/trame-slicer/commit/8ecc4a457a18ee0df86b3256817fae9ac2f71159))

- **segmentation**: Add possibility to delete point from ongoing segment polygon draw
  ([`c7ff879`](https://github.com/KitwareMedical/trame-slicer/commit/c7ff8798ad822361c4cedcd401ec654a92398039))

- **segmentation**: Add volume intensity mask effect
  ([`ef17dbd`](https://github.com/KitwareMedical/trame-slicer/commit/ef17dbd757657d4e25123a2a1fc5ce7b48d3f310))

- **segmentation**: Improve draw segmentation effect
  ([`ea593c7`](https://github.com/KitwareMedical/trame-slicer/commit/ea593c7d31b8807bd24572bba9e166a01e9835c5))

- **threshold**: Synchronize blink state for all views
  ([`268532f`](https://github.com/KitwareMedical/trame-slicer/commit/268532f34e38179102a12258f1a9b621829ff96e))

### Refactoring

- Move sources to src folder
  ([`83c2bfb`](https://github.com/KitwareMedical/trame-slicer/commit/83c2bfb852d012854752fa258851222753705bc4))

- **apps**: Cleanup the medical viewer app
  ([`85c9a39`](https://github.com/KitwareMedical/trame-slicer/commit/85c9a3989f77a3ebba6947e652708f5999a956e8))

- **segmentation**: Split segmentation threshold effect file
  ([`9df1bc4`](https://github.com/KitwareMedical/trame-slicer/commit/9df1bc4ceaa8de53b975f2e081b40f7495f946c8))


## v1.10.0 (2026-04-15)

### Bug Fixes

- **LayoutManager**: Fix current_layout_changed not emitted
  ([`60cc893`](https://github.com/KitwareMedical/trame-slicer/commit/60cc893efb2a3d9f896d3ac4280278ffaa91152e))

- **LayoutManager**: Fix register_layouts_changed signal
  ([`1558ca2`](https://github.com/KitwareMedical/trame-slicer/commit/1558ca268bceaad110706ba00d021261b6b691b8))

- **views**: Fix direct_view_factory imports
  ([`55b4519`](https://github.com/KitwareMedical/trame-slicer/commit/55b45191e869270d5369e80084b85fef58e1bbbd))

### Documentation

- Fix pip install and add examples to read the docs
  ([`5323e5a`](https://github.com/KitwareMedical/trame-slicer/commit/5323e5a1ad13e6ca16ad7f40e2a6b058cd95cd5b))

- Update feature list and built in effects
  ([`992d95e`](https://github.com/KitwareMedical/trame-slicer/commit/992d95e90ca5873702e0a141bce3e44b8ab6048a))

- **dynamic_select_logic**: Fix import
  ([`8ac910b`](https://github.com/KitwareMedical/trame-slicer/commit/8ac910bcbd599aeae1985f0ce3f6eecc814f1959))

- **introduction**: Fix typo and add link to trame-rca
  ([`704be94`](https://github.com/KitwareMedical/trame-slicer/commit/704be94f92ed3407206fd9f41a8f64794b8d68e2))

- **medical example**: Fix overflow in segmentation panel
  ([`5241085`](https://github.com/KitwareMedical/trame-slicer/commit/52410856400faf06ac212718b6afc67aec55a226))

### Features

- **segmentation**: Add Draw segmentation effect
  ([`4ee47f0`](https://github.com/KitwareMedical/trame-slicer/commit/4ee47f02dfe439c064528c1be222bb4b38eb842d))

- **segmentation**: Add editable area control
  ([`e9cefa0`](https://github.com/KitwareMedical/trame-slicer/commit/e9cefa06ad73da90189cf4553a3097dfe15dd816))

- **segmentation**: Add interactive edition methods to islands segmentation effect
  ([`b83cf89`](https://github.com/KitwareMedical/trame-slicer/commit/b83cf8912c63d22fa892f94f22b6d0a1cfbbf0dd))

- **segmentation**: Add logical operators effect
  ([`dcdbea0`](https://github.com/KitwareMedical/trame-slicer/commit/dcdbea077426b645aa210d99acc76cffbad0023c))

- **segmentation**: Add parametrization to Scissors effect
  ([`75ef9ca`](https://github.com/KitwareMedical/trame-slicer/commit/75ef9ca66e614da5a404379742031447fa50086c))

- **segmentation**: Add smoothing effect
  ([`d0ffaf4`](https://github.com/KitwareMedical/trame-slicer/commit/d0ffaf47b685c77814ae6c6ae9aa69c54977e5d3))

- **views**: Add DirectViewFactory for serverless apps
  ([`a5eec05`](https://github.com/KitwareMedical/trame-slicer/commit/a5eec057be40da67c6eb8f3eeaf84c98b79ab49e))

- **views**: Update view properties in direct mode
  ([`f5f071b`](https://github.com/KitwareMedical/trame-slicer/commit/f5f071b55ec2448becc895d84c891fd03bc008aa))

### Testing

- **LayoutManager**: Add signal emission tests
  ([`94f48e1`](https://github.com/KitwareMedical/trame-slicer/commit/94f48e14c93910952c6077338b32bb0f8621dc44))


## v1.9.0 (2026-03-19)

### Bug Fixes

- **segmentation**: Fix error with segmentation effect after paint erase
  ([`5176379`](https://github.com/KitwareMedical/trame-slicer/commit/51763799da13bf7a964d4bd389e32c8c79eff855))

### Chores

- Update validate-pyproject precommit hook
  ([`cc15d68`](https://github.com/KitwareMedical/trame-slicer/commit/cc15d686955c9b1650d3420dd4f62a2c1dd82456))

### Code Style

- Change imports due to minimum python version bump
  ([`3860a60`](https://github.com/KitwareMedical/trame-slicer/commit/3860a607acc8ee3a1983aa4f189149facdf61449))

### Continuous Integration

- Update test and merge script to use standalone deps preset
  ([`bba9ab0`](https://github.com/KitwareMedical/trame-slicer/commit/bba9ab0a54eea765d1a96e3cae117a0fb626c873))

### Documentation

- Add Kitware Europe as an author
  ([`89fe097`](https://github.com/KitwareMedical/trame-slicer/commit/89fe097b2378a90e9e7143869ec8e693a07f1d97))

- Add project urls
  ([`d72fbb8`](https://github.com/KitwareMedical/trame-slicer/commit/d72fbb87decff16458c0913be931a59211df6942))

- Create minimal example folder
  ([`b2a3a2b`](https://github.com/KitwareMedical/trame-slicer/commit/b2a3a2ba56b51698ab2d90fd43861351200a1b37))

- Fix minimal trame example layout manager creation
  ([`9ced46c`](https://github.com/KitwareMedical/trame-slicer/commit/9ced46c9ec7c36758e88c63c690d510027c76cb8))

- **example**: Improve example
  ([`ce92b4c`](https://github.com/KitwareMedical/trame-slicer/commit/ce92b4cb13adedd1203974069359edd8bc0aceb7))

- **minimal**: Remove unnecessary empty view in plotly example
  ([`13b244c`](https://github.com/KitwareMedical/trame-slicer/commit/13b244c70feee63bb511ee2a7951dde43f0a494a))

### Features

- Change import locations to support running against slicer-core
  ([`718921c`](https://github.com/KitwareMedical/trame-slicer/commit/718921cdf701f30e3244c1bc304191fa31223f4e))

- Switch to slicer-core
  ([`7bd2a08`](https://github.com/KitwareMedical/trame-slicer/commit/7bd2a0869b36b55d8b659008edcb47fff5418376))

- **example**: Add option to change paint-erase brush size with mouse wheel
  ([`d3bbc80`](https://github.com/KitwareMedical/trame-slicer/commit/d3bbc802137892aacb84150fca18e957ece9d38a))


## v1.8.0 (2026-02-09)

### Bug Fixes

- **dataclass_proxy**: Return None for other node types
  ([`0b4a88f`](https://github.com/KitwareMedical/trame-slicer/commit/0b4a88f305ec388cd4322806fe470b68b6aa9fc0))

### Chores

- Add parallel test execution
  ([`e1ff161`](https://github.com/KitwareMedical/trame-slicer/commit/e1ff161aa2886abf02afd514d304c0b880f1d363))

- Force changelog update
  ([`cdf8f80`](https://github.com/KitwareMedical/trame-slicer/commit/cdf8f80ad207b9bcd3c0a0db0cd79bf585fa04e7))

- Update semantic release config
  ([`b3eb4c7`](https://github.com/KitwareMedical/trame-slicer/commit/b3eb4c7ba1cd1841c249f83dda94349fe3edc8e7))

### Documentation

- **examples**: Add minimal trame slicer app
  ([`c54fad0`](https://github.com/KitwareMedical/trame-slicer/commit/c54fad0476d145510bdf06dcaf425290a61624a7))

### Features

- **abstract_view**: Add access to displayable manager
  ([`737a721`](https://github.com/KitwareMedical/trame-slicer/commit/737a721693a53aca15b901b9b684e79b9cb45f7c))

- **io_manager**: Add write volume
  ([`c1ebafe`](https://github.com/KitwareMedical/trame-slicer/commit/c1ebafefb47ff61eea49eb3d4356f07a9d42e732))

- **segmentation**: Add segment border thickness control
  ([`411001d`](https://github.com/KitwareMedical/trame-slicer/commit/411001d8f2c46f2f1d77175a097bac0155739b6b))

- **volumes**: Add volume display presets
  ([`284c445`](https://github.com/KitwareMedical/trame-slicer/commit/284c445d944b7a56c8bfb15072e278f00af3127f))

### Refactoring

- **ui**: Move example SliderState to trame_slicer.ui
  ([`138ec6f`](https://github.com/KitwareMedical/trame-slicer/commit/138ec6fa7d87e6343903bd030218c615d8c73e28))

### Testing

- Fix test_abstract_view
  ([`fe66c59`](https://github.com/KitwareMedical/trame-slicer/commit/fe66c5962ff87fff620eac8a5bc47a585cc59b1a))


## Unreleased

### Bug Fixes

- **dataclass_proxy**: Return None for other node types
  ([`0b4a88f`](https://github.com/KitwareMedical/trame-slicer/commit/0b4a88f305ec388cd4322806fe470b68b6aa9fc0))

### Chores

- Add parallel test execution
  ([`e1ff161`](https://github.com/KitwareMedical/trame-slicer/commit/e1ff161aa2886abf02afd514d304c0b880f1d363))

- Update semantic release config
  ([`b3eb4c7`](https://github.com/KitwareMedical/trame-slicer/commit/b3eb4c7ba1cd1841c249f83dda94349fe3edc8e7))

### Documentation

- **examples**: Add minimal trame slicer app
  ([`c54fad0`](https://github.com/KitwareMedical/trame-slicer/commit/c54fad0476d145510bdf06dcaf425290a61624a7))

### Features

- **io_manager**: Add write volume
  ([`c1ebafe`](https://github.com/KitwareMedical/trame-slicer/commit/c1ebafefb47ff61eea49eb3d4356f07a9d42e732))

- **segmentation**: Add segment border thickness control
  ([`411001d`](https://github.com/KitwareMedical/trame-slicer/commit/411001d8f2c46f2f1d77175a097bac0155739b6b))

- **volumes**: Add volume display presets
  ([`284c445`](https://github.com/KitwareMedical/trame-slicer/commit/284c445d944b7a56c8bfb15072e278f00af3127f))

### Refactoring

- **ui**: Move example SliderState to trame_slicer.ui
  ([`138ec6f`](https://github.com/KitwareMedical/trame-slicer/commit/138ec6fa7d87e6343903bd030218c615d8c73e28))

### Testing

- Fix test_abstract_view
  ([`fe66c59`](https://github.com/KitwareMedical/trame-slicer/commit/fe66c5962ff87fff620eac8a5bc47a585cc59b1a))


## v1.7.2 (2025-12-17)

### Bug Fixes

- **rca_view**: Fix rca side effect with vtkWindowToImageFilter
  ([`d72a0d7`](https://github.com/KitwareMedical/trame-slicer/commit/d72a0d7e309227a59eb539ded8292d9acf8fba1b))

- **views**: Fix registration of builtin displayable managers
  ([`b07b3d4`](https://github.com/KitwareMedical/trame-slicer/commit/b07b3d45d83a3c2975c4f7bdf8556c20e354d6df))


## v1.7.1 (2025-12-11)

### Bug Fixes

- **examples**: Fix examples for Slicer trame
  ([`88d9d16`](https://github.com/KitwareMedical/trame-slicer/commit/88d9d165423fd2cb4a748591bab52c6fccea9ce3))


## v1.7.0 (2025-12-09)

### Bug Fixes

- **seg**: Trigger modified on undo and redo operations
  ([`34b3481`](https://github.com/KitwareMedical/trame-slicer/commit/34b3481602a420f057f612ef3fb25a78166ffdb6))

- **segmentation_effect_threshold**: Reduce blink refresh rate
  ([`82128f1`](https://github.com/KitwareMedical/trame-slicer/commit/82128f19c34bb77617873dcdef3e8f093713be70))

### Chores

- Activate test CI
  ([`8ddad98`](https://github.com/KitwareMedical/trame-slicer/commit/8ddad98bbcb1746dc81b3b19699fc0c82e852e09))

- Add CI code coverage upload
  ([`4bef881`](https://github.com/KitwareMedical/trame-slicer/commit/4bef8812301ebe16ceb9fd57339bc609296a52eb))

### Documentation

- Fix read the docs generation
  ([`86fd515`](https://github.com/KitwareMedical/trame-slicer/commit/86fd515e30734e7e694c093b82d96aeeb31f4556))

- Improve documentation
  ([`e3963f6`](https://github.com/KitwareMedical/trame-slicer/commit/e3963f60a6a58e8c9ffcd5ed96212831abcece08))

- **example**: Add directory load button in example
  ([`a2bb411`](https://github.com/KitwareMedical/trame-slicer/commit/a2bb4116354881908c4a116983a622baaf587ae1))

- **example**: Use VFileInput for file inputs
  ([`44a991e`](https://github.com/KitwareMedical/trame-slicer/commit/44a991e34923a2907044f8bb10407d57d790e423))

- **examples**: Add segmentation example app
  ([`9ede25a`](https://github.com/KitwareMedical/trame-slicer/commit/9ede25a2599f5df459df4f95452debd58721c4e0))

- **readme**: Add turbo-jpeg installation note to README
  ([`55f8813`](https://github.com/KitwareMedical/trame-slicer/commit/55f8813515b64a0fb8078956f8b3104ca807667e))

### Features

- **segmentation**: Add island segmentation
  ([`e60a649`](https://github.com/KitwareMedical/trame-slicer/commit/e60a6491afa242c4061181e19d88fe92547cec34))

- **segmentation**: Add undo command grouping
  ([`2730273`](https://github.com/KitwareMedical/trame-slicer/commit/27302735bf9d08e4d0670f733e46c93e6f028734))

### Refactoring

- Remove unused utils files
  ([`c5c0453`](https://github.com/KitwareMedical/trame-slicer/commit/c5c0453c00d7f422c13974c866422c19a1c98aa2))


## v1.6.3 (2025-11-15)

### Bug Fixes

- Fix cursor offset in views
  ([`ef8670c`](https://github.com/KitwareMedical/trame-slicer/commit/ef8670cbba83cf8294b520448fc30ff306b52da3))


## v1.6.2 (2025-11-07)

### Bug Fixes

- **threshold_effect**: Fix threshold undo/redo
  ([`0a9786f`](https://github.com/KitwareMedical/trame-slicer/commit/0a9786f00e427d21207a7c8609519eea84eb7f48))


## v1.6.1 (2025-11-07)

### Bug Fixes

- Fix import for Slicer trame
  ([`5e57b47`](https://github.com/KitwareMedical/trame-slicer/commit/5e57b476fed1f4e494c787d859f409cb6d91fa4e))


## v1.6.0 (2025-11-06)

### Features

- **segmentation**: Add threshold effect
  ([`3257017`](https://github.com/KitwareMedical/trame-slicer/commit/3257017c65978088afe8de0e7b57e0071c9d34d8))


## v1.5.1 (2025-11-04)

### Bug Fixes

- **view_manager**: Fix mpr interaction not working after scene load
  ([`1aa013a`](https://github.com/KitwareMedical/trame-slicer/commit/1aa013aaf09dde7a4fcc3e37d2cf597e043487f3))

- **views**: Fix default render window multi samples
  ([`3845258`](https://github.com/KitwareMedical/trame-slicer/commit/3845258b9f41e6300a1251b1670ce34b924318f5))

- **views**: Fix reset camera to use screen space
  ([`a2d915d`](https://github.com/KitwareMedical/trame-slicer/commit/a2d915d50cdbaa2c69e4ed8b01fc188bbe0f3376))

### Documentation

- **examples**: Add scene loading in medical viewer example
  ([`6ceed5e`](https://github.com/KitwareMedical/trame-slicer/commit/6ceed5ed1d1048dffc66d06c9fadf5ee3e2a65f0))


## v1.5.0 (2025-10-27)

### Bug Fixes

- Fix application behavior on scene clear
  ([`40c054d`](https://github.com/KitwareMedical/trame-slicer/commit/40c054dce0e8a81e9c4bec9d51b7cc50dbf6769b))

### Documentation

- Update wheels link
  ([`dd1dffa`](https://github.com/KitwareMedical/trame-slicer/commit/dd1dffacdb5471278b4ef7f23326e2d59b9d0b28))

### Features

- **views**: Add api to hide volumes
  ([`44650ec`](https://github.com/KitwareMedical/trame-slicer/commit/44650eca48756e67235921d200eee77b9cc7bc31))

- **volume_rendering**: Add toggle roi node visibility
  ([`df10daf`](https://github.com/KitwareMedical/trame-slicer/commit/df10daf32eea99436fa78697f656f6b5ba3b3ea5))

- **volume_rendering**: Add VR opacity setting
  ([`6d00ead`](https://github.com/KitwareMedical/trame-slicer/commit/6d00eade5e949d26f96f85d5ab128e23a396b2a2))


## v1.4.0 (2025-10-23)

### Bug Fixes

- Fix application crash on switching volume
  ([`bc3533c`](https://github.com/KitwareMedical/trame-slicer/commit/bc3533c83fca59a80fac609342ab2000bed49749))

- **layout_manager**: Fix layout manager compatibility with child server pattern
  ([`a1f6a5f`](https://github.com/KitwareMedical/trame-slicer/commit/a1f6a5ff81c2fa962290ec06a6d93e38e8625e8d))

- **layout_manager**: Fix layout manager initialization
  ([`b8c2c88`](https://github.com/KitwareMedical/trame-slicer/commit/b8c2c88e2e1b7c2e9f5e0d90052e098f676c3faa))

- **layout_manager**: Fix layout manager virtual node
  ([`41cfaed`](https://github.com/KitwareMedical/trame-slicer/commit/41cfaed2ef7b0dd116a45762e98997dadd684248))

- **views**: Fix cross hair compatibility
  ([`f1d7bec`](https://github.com/KitwareMedical/trame-slicer/commit/f1d7becf038834786de369de4d937ac69bdf6080))

### Documentation

- Update download documentation
  ([`e8cf769`](https://github.com/KitwareMedical/trame-slicer/commit/e8cf7694afba0af7343d8f0fd452a2bcac624175))

- Update technical debt
  ([`f64e1b8`](https://github.com/KitwareMedical/trame-slicer/commit/f64e1b89509d1d8d881a2e957a2b40c4cb347da5))

### Features

- **rca_view**: Add cursor forwarding
  ([`667a98b`](https://github.com/KitwareMedical/trame-slicer/commit/667a98bc297f305fbd3a9aeaeb692ca17572afed))

- **segmentation**: Segmentation refactoring
  ([`38c78b2`](https://github.com/KitwareMedical/trame-slicer/commit/38c78b2e0b908082f9b8b6a6f7001ca5a9981753))

- **slicer_app**: Module logic registration mechanism
  ([`725392a`](https://github.com/KitwareMedical/trame-slicer/commit/725392a3701858506970d2b3053ee50f67f5afac))

### Refactoring

- Add modified event for SlicerWrapper
  ([`51d93d5`](https://github.com/KitwareMedical/trame-slicer/commit/51d93d59bbb6e963352a9940862313ed84275849))

- Move segmentation display to dedicated class
  ([`7815914`](https://github.com/KitwareMedical/trame-slicer/commit/7815914811ed167fb89cd72241496d92633f3415))

- Remove tests/data from gitignore
  ([`60c70b7`](https://github.com/KitwareMedical/trame-slicer/commit/60c70b743ecc071d3b8a89a0691e1eb6975c91c1))

- Remove vtk event dispatcher
  ([`2452657`](https://github.com/KitwareMedical/trame-slicer/commit/245265763ab5df7c54e4e257f60f3cdbb4bc7bdb))

### Testing

- Add test data as git submodule
  ([`7f0f3c0`](https://github.com/KitwareMedical/trame-slicer/commit/7f0f3c0d5727f24ebdbcc092e8d902650338a244))

- Add timeout for tests with async playwright
  ([`61df75a`](https://github.com/KitwareMedical/trame-slicer/commit/61df75a47139ee68b3a3bbc74461670be444e511))

- Test layout manager with child servers
  ([`5fe432a`](https://github.com/KitwareMedical/trame-slicer/commit/5fe432a3d7aa8f004f34ea2fdeb1a46e47237869))

- Update medical example test
  ([`ebcb898`](https://github.com/KitwareMedical/trame-slicer/commit/ebcb89836a02ea3e36d56b39aad905b3e344e794))

- Update tests to playwright
  ([`cd96236`](https://github.com/KitwareMedical/trame-slicer/commit/cd96236b914bcdbe549e089b60f853fd439c8666))


## v1.3.0 (2025-09-29)

### Features

- **rca_view**: Add event throttle and compression
  ([`be53e0f`](https://github.com/KitwareMedical/trame-slicer/commit/be53e0f23d2fb3ff9e759c9887f35eef86583823))

- **view_manager**: Add support for non Slicer view types
  ([`b88106d`](https://github.com/KitwareMedical/trame-slicer/commit/b88106d6a54a7efbe6fa2c8e275306525f4ef105))


## v1.2.0 (2025-09-15)

### Bug Fixes

- **segmentation**: Add validity checks to display node getters in segmentation
  ([`d286ed5`](https://github.com/KitwareMedical/trame-slicer/commit/d286ed53fbb4d13dd2dc84c026421ea4126d25ab))

- **views**: Render slice views on foreground opacity change
  ([`6155258`](https://github.com/KitwareMedical/trame-slicer/commit/615525842f0a4a297aa2366dddee241d72abc885))

### Chores

- Change release to workflow_dispatch
  ([`b5a39cc`](https://github.com/KitwareMedical/trame-slicer/commit/b5a39cc83e8a25f9554fb09a021de5361381f676))

### Features

- **views**: Enable blend rendering of two volumes in 2D views
  ([`83228c8`](https://github.com/KitwareMedical/trame-slicer/commit/83228c84b1d311ab22383ce7479814c89930c8f4))


## v1.1.0 (2025-08-07)

### Bug Fixes

- **view_layout_definition**: Add missing layout color to properties
  ([`c5353ae`](https://github.com/KitwareMedical/trame-slicer/commit/c5353ae106e0e70d37d413534308885f5399717d))

### Chores

- Update dependencies for the library
  ([`f827ce3`](https://github.com/KitwareMedical/trame-slicer/commit/f827ce37ed7c3d17637f0b45268eed5a0e41b520))

- **gh-action**: Add dry-run semantic release
  ([`58bc243`](https://github.com/KitwareMedical/trame-slicer/commit/58bc243114fe8499487f7322c00383943e24e06c))

### Documentation

- Add technical debt and architecture design docs
  ([`a24fcbb`](https://github.com/KitwareMedical/trame-slicer/commit/a24fcbbe3ad5542079c6dbd2bb8dd964538f4920))

### Features

- **views**: Add block rendering
  ([`b63d075`](https://github.com/KitwareMedical/trame-slicer/commit/b63d075ff61a5e56a4ce75676aa5eed8c1d4ea2a))

- **views**: Add thick slab reconstruction
  ([`b176246`](https://github.com/KitwareMedical/trame-slicer/commit/b176246a0f703a61112470845d37163ddfdf4461))

- **views**: Factorize displayable manager init
  ([`03fa63f`](https://github.com/KitwareMedical/trame-slicer/commit/03fa63f44d573c53de738a3b0ab605bb92caa680))

- **views**: Improve RCA render performance
  ([`5f0e1dc`](https://github.com/KitwareMedical/trame-slicer/commit/5f0e1dc5fd7ccb3238a31195243ed624378619f7))

- **volume_rendering**: Add crop_logic property
  ([`9cb26a9`](https://github.com/KitwareMedical/trame-slicer/commit/9cb26a9d93a8faff452a094c0a9882e9ccd968d2))

### Refactoring

- **views**: Refactor expected view types to enums
  ([`b0e1567`](https://github.com/KitwareMedical/trame-slicer/commit/b0e156704a693bdc57433be74799ee219c66614a))


## v1.0.0 (2025-06-18)

### Documentation

- Update README.md with grant references
  ([`904d46e`](https://github.com/KitwareMedical/trame-slicer/commit/904d46efabd82572bca6d27cc1636af663e8480a))


## v0.7.1 (2025-05-20)

### Bug Fixes

- **segmentation**: Fix scissors effect for python 3.9
  ([`0e28b3e`](https://github.com/KitwareMedical/trame-slicer/commit/0e28b3e6a54eb78660bf8ea673119436063d65b9))

- **views**: Fix slice views default tag
  ([`96e5f1e`](https://github.com/KitwareMedical/trame-slicer/commit/96e5f1e6a8a7208fc1a94b9c925d4937ed7f4101))


## v0.7.0 (2025-05-15)

### Code Style

- Update format line length
  ([`3c0f912`](https://github.com/KitwareMedical/trame-slicer/commit/3c0f912ca6f130d62a9a2ca05d785ece368f7459))

### Features

- **python-version**: Add support for Python 3.9
  ([`b90e449`](https://github.com/KitwareMedical/trame-slicer/commit/b90e449a98de40e7179701d6cab061243dce70d1))


## v0.6.0 (2025-05-07)

### Bug Fixes

- **views**: Fix 3d picking logic
  ([`727f77f`](https://github.com/KitwareMedical/trame-slicer/commit/727f77fa5564d7d5468689f49e65c3474c6a434c))

### Features

- **core**: Add markups logic
  ([`4dce7ba`](https://github.com/KitwareMedical/trame-slicer/commit/4dce7ba556fb724bcd9c1825047bc11ca9f8f8bc))


## v0.5.0 (2025-04-29)

### Bug Fixes

- **segmentation**: Fix wrong segmentation typehints
  ([`015d43e`](https://github.com/KitwareMedical/trame-slicer/commit/015d43ef7baf362e97042af64fd9f2de87520c68))

### Chores

- **pre-commit**: Add commit lint rule
  ([`0ebbfc4`](https://github.com/KitwareMedical/trame-slicer/commit/0ebbfc4b94bfa1f1930c418e86da2b6b3bc98be8))

### Features

- **segmentation**: Add segments visibility control
  ([`af7f1bc`](https://github.com/KitwareMedical/trame-slicer/commit/af7f1bceb228b09a56deefda97f7c75713ef8a6a))


## v0.4.0 (2025-04-24)

### Bug Fixes

- **typing**: Fix load_dcm_volumes return typing
  ([`75dc5e2`](https://github.com/KitwareMedical/trame-slicer/commit/75dc5e2be80fa0d2421038b16962063051ccf249))

### Chores

- **CHANGELOG**: Enable back change log
  ([`730c52f`](https://github.com/KitwareMedical/trame-slicer/commit/730c52f44741fd78ad30983929bc9f85a52471f8))

### Features

- **view_manager**: Add filter access on visible layout views
  ([`4d1091d`](https://github.com/KitwareMedical/trame-slicer/commit/4d1091d8475efa413a8339e3e67d12b7c80e1580))

- **volume_rendering**: Add volume ROI crop
  ([`05e91b8`](https://github.com/KitwareMedical/trame-slicer/commit/05e91b8541148fc11f65793cabe1c83784480b7e))

- **volume_window_level**: Add Window/Level
  ([`3c3a6f5`](https://github.com/KitwareMedical/trame-slicer/commit/3c3a6f57b84564aa702a4b60ef9d07f6f11601df))


## v0.3.0 (2025-04-23)

### Features

- **segmentation**: Add segment opacity control
  ([`8f9a084`](https://github.com/KitwareMedical/trame-slicer/commit/8f9a08463dc362cda711065914fbae0e206a685d))


## v0.2.2 (2025-04-23)

### Bug Fixes

- **segmentation**: Fix non-opaque 3D segments transparency
  ([`651553f`](https://github.com/KitwareMedical/trame-slicer/commit/651553f05e8fd1319d213d5862a29d64a5eeadd0))


## v0.2.1 (2025-04-23)

### Bug Fixes

- **slice_view**: Fix fit to content
  ([`a60f792`](https://github.com/KitwareMedical/trame-slicer/commit/a60f79264acfa0af63b594bf66381914b1d88093))

### Chores

- **git**: Remove CHANGELOG tracking
  ([`3466b68`](https://github.com/KitwareMedical/trame-slicer/commit/3466b68100c6b20fbafbab7338ab70d26e10617d))


## v0.2.0 (2025-04-16)

### Features

- **io_manager**: Add scene save to MRB / MRML
  ([`1a1a2b3`](https://github.com/KitwareMedical/trame-slicer/commit/1a1a2b3cc39252189cd367278b1c3025beba652b))


## v0.1.0 (2025-04-14)

### Features

- **api**: Change paths to use slicer package
  ([`e2639ad`](https://github.com/KitwareMedical/trame-slicer/commit/e2639ad6736203af0a6b6545c78ddca3b8c641ca))

- **segmentation**: (WIP) Add segment editor
  ([`8702402`](https://github.com/KitwareMedical/trame-slicer/commit/870240271255ca84020d0399653f188340361955))

- **segmentation**: Refactoring
  ([`3deb00c`](https://github.com/KitwareMedical/trame-slicer/commit/3deb00c6886b666c51bd22b301f3a02bc02341ad))

- **segmentation**: Scissor effect in slice views
  ([`5b55f3b`](https://github.com/KitwareMedical/trame-slicer/commit/5b55f3be491c7be9702c389b6165112de3d46419))


## v0.0.2 (2025-04-08)

### Bug Fixes

- **packaging**: Add missing manifest file
  ([`51bc005`](https://github.com/KitwareMedical/trame-slicer/commit/51bc0059da861458c0e968b3d37979021f06614f))

- **view**: Fix resize hang on linux
  ([`27c2a93`](https://github.com/KitwareMedical/trame-slicer/commit/27c2a93736ba01d84590842f0a5ea8b58f95d1c7))

- **view**: Rollback monitored resize event
  ([`f2de24e`](https://github.com/KitwareMedical/trame-slicer/commit/f2de24e316ab137dd52735204788e4bb50542e6a))

### Documentation

- Add missing acknowledgments
  ([`032f400`](https://github.com/KitwareMedical/trame-slicer/commit/032f400c0004369eddb55b19a5174d3b997d3e96))

### Features

- V0.0.2
  ([`e0128d6`](https://github.com/KitwareMedical/trame-slicer/commit/e0128d6eebde256bd4c510be1f4d8b1170431ff0))

- **layout**: Add argument to specify layout size
  ([`4f3c0a4`](https://github.com/KitwareMedical/trame-slicer/commit/4f3c0a4f499f8e58ea3168ad1ce5afe7fb0c329d))

- **rca_view**: Bump RCA version
  ([`3626778`](https://github.com/KitwareMedical/trame-slicer/commit/3626778b06a9d09fe372218239ca92c80105631a))

- **view**: Update interactor resize event
  ([`05e7267`](https://github.com/KitwareMedical/trame-slicer/commit/05e7267a2eea3a953fa5fdc45b401401e898f4e2))

- **view_layout**: Add quick access to 3d view properties
  ([`b1fefcd`](https://github.com/KitwareMedical/trame-slicer/commit/b1fefcdad50c05506b670451a695b66b9856a77a))

- **views**: Add zoom in / out
  ([`99cf3e9`](https://github.com/KitwareMedical/trame-slicer/commit/99cf3e94724bedee7d8c229620910b038806a2ee))


## v0.0.1 (2025-01-30)

- Initial Release
