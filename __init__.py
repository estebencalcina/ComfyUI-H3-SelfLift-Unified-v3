from .scene_nodes import H3SceneProject, H3SceneTail, H3SceneJoin
from .refmod_runtime.loader import H3UnifiedRefModsLoader, H3UnifiedRefModApply
from .sampler import H3UnifiedSampler
NODE_CLASS_MAPPINGS = {
    'H3UnifiedProject': H3SceneProject,
    'H3UnifiedRefModsLoader': H3UnifiedRefModsLoader,
    'H3UnifiedRefModApply': H3UnifiedRefModApply,
    'H3UnifiedSampler': H3UnifiedSampler,
    'H3UnifiedTail': H3SceneTail,
    'H3UnifiedJoin': H3SceneJoin,
}
NODE_DISPLAY_NAME_MAPPINGS = {
    'H3UnifiedProject': 'H3 Unified · Project & Scenes',
    'H3UnifiedRefModsLoader': 'H3 Unified · Load RefMods (8 slots)',
    'H3UnifiedRefModApply': 'H3 Unified · Apply RefMods',
    'H3UnifiedSampler': 'H3 Unified · SelfLift Sampler',
    'H3UnifiedTail': 'H3 Unified · Previous Context',
    'H3UnifiedJoin': 'H3 Unified · Join AV',
}
WEB_DIRECTORY = './web'
print('[H3 SelfLift Unified] 6 unique nodes registered; RefMods and SelfLift bundled')
