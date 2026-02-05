`uv run python debug_record.py`
Total events: 32

=== Event 0 ===
Namespace: ()
Stream mode: updates
Data type: <class 'dict'>
Data: {'PatchToolCallsMiddleware.before_agent': {'messages': Overwrite(value=[HumanMessage(content='test', additional_kwargs={}, response_metadata={}, id='04568c7d-0900-42d7-950f-f2661af65d73')])}}

=== Event 1 ===
Namespace: ()
Stream mode: updates
Data type: <class 'dict'>
Data: {'SummarizationMiddleware.before_model': None}

=== Event 2 ===
Namespace: ()
Stream mode: messages
Data type: <class 'tuple'>
Data: (AIMessageChunk(content=[], additional_kwargs={'function_call': {'name': 'task', 'arguments': '{"description": "Create a file named /hello.md with the content \\"hello world\\".", "subagent_type": "general-purpose"}'}, '__gemini_function_call_thought_signatures__': {'c878a688-84ed-4442-a104-328bab958a66': 'EsgDCsUDAb4+9vvCzM4Vkp2ZcMfxPhxI2nP9Ch6imAm6AkuN5mJP4P4vWkuxRpZDLjlSznSYVZJ7yTdcr/10dQ2t1YFahQyDmcFpDCv+sBJ3FOxu+5AfUhIAmBh96dSJVIOYqj8tFzLNRzQtI/SEOnU23mnZpzIiWJceBS1q9jwrh1SFI/CQW0895A1bfFrPBn4Y0vbFo1wkz2DcScpKAPicsBwtaliK2NiIQR/yR7hVLH3/j5KTLcFp1IebMqFo/9qgo8R5JyDTwUSZ3DbQLk4q24MENTwMoV83qYRh/YSFJXpsZxyqfXyvXER+3C+zcfrKFW7ziD4zKK6RfLojN4jQdowUofPo+9MQmZ/WKODoAYeEdwC6xCWL4ir6V3ivTo/6UVbQc5InQggqRpy8Zj5YsIbffNVLpsbJ+6Xo3LCeFMuvdXJY1bKMFlFsKWgjk7DvhMSig7Az39XPWk5xqO85WBrGjwcyK5td0j3ec8GxtkRxMDmFH6wjWc7U0T820W1m2ZdREZtr78wexB2QDMUIoGWG4Q1CwoVMnxh3ha0zrt6iBpw+eFay/b/2oPdWFgnOca0HW4c2akZgqAU7bwxBR1mbrNPHDjJ0'}}, response_metadata={'safety_ratings': [], 'model_provider': 'google_genai'}, id='lc_run--019c2c9d-04c4-7c80-ad65-b0c6dcbde351', tool_calls=[{'name': 'task', 'args': {'description': 'Create a file named /hello.md with the content "hello world".', 'subagent_type': 'general-purpose'}, 'id': 'c878a688-84ed-4442-a104-328bab958a66', 'type': 'tool_call'}], invalid_tool_calls=[], usage_metadata={'input_tokens': 5008, 'output_tokens': 127, 'total_tokens': 5135, 'input_token_details': {'cache_read': 0}, 'output_token_details': {'reasoning': 88}}, tool_call_chunks=[{'name': 'task', 'args': '{"description": "Create a file named /hello.md with the content \\"hello world\\".", "subagent_type": "general-purpose"}', 'id': 'c878a688-84ed-4442-a104-328bab958a66', 'index': None, 'type': 'tool_call_chunk'}]), {'lc_agent_name': 'main-agent', 'thread_id': 'default', 'langgraph_step': 3, 'langgraph_node': 'model', 'langgraph_triggers': ('branch:to:model',), 'langgraph_path': ('__pregel_pull', 'model'), 'langgraph_checkpoint_ns': 'model:da000586-58ca-bac4-2378-05b8fd459587', 'checkpoint_ns': 'model:da000586-58ca-bac4-2378-05b8fd459587', 'ls_provider': 'google_genai', 'ls_model_name': 'gemini-3-flash-preview', 'ls_model_type': 'chat', 'ls_temperature': 1.0})

=== Event 3 ===
Namespace: ()
Stream mode: messages
Data type: <class 'tuple'>
Data: (AIMessageChunk(content=[], additional_kwargs={}, response_metadata={'finish_reason': 'STOP', 'model_name': 'gemini-3-flash-preview', 'safety_ratings': [], 'model_provider': 'google_genai'}, id='lc_run--019c2c9d-04c4-7c80-ad65-b0c6dcbde351', tool_calls=[], invalid_tool_calls=[], usage_metadata={'output_tokens': 0, 'input_token_details': {'cache_read': 4048}, 'input_tokens': 0, 'output_token_details': {'reasoning': 0}, 'total_tokens': 0}, tool_call_chunks=[]), {'lc_agent_name': 'main-agent', 'thread_id': 'default', 'langgraph_step': 3, 'langgraph_node': 'model', 'langgraph_triggers': ('branch:to:model',), 'langgraph_path': ('__pregel_pull', 'model'), 'langgraph_checkpoint_ns': 'model:da000586-58ca-bac4-2378-05b8fd459587', 'checkpoint_ns': 'model:da000586-58ca-bac4-2378-05b8fd459587', 'ls_provider': 'google_genai', 'ls_model_name': 'gemini-3-flash-preview', 'ls_model_type': 'chat', 'ls_temperature': 1.0})

=== Event 4 ===
Namespace: ()
Stream mode: messages
Data type: <class 'tuple'>
Data: (AIMessageChunk(content=[], additional_kwargs={}, response_metadata={}, id='lc_run--019c2c9d-04c4-7c80-ad65-b0c6dcbde351', tool_calls=[], invalid_tool_calls=[], tool_call_chunks=[], chunk_position='last'), {'lc_agent_name': 'main-agent', 'thread_id': 'default', 'langgraph_step': 3, 'langgraph_node': 'model', 'langgraph_triggers': ('branch:to:model',), 'langgraph_path': ('__pregel_pull', 'model'), 'langgraph_checkpoint_ns': 'model:da000586-58ca-bac4-2378-05b8fd459587', 'checkpoint_ns': 'model:da000586-58ca-bac4-2378-05b8fd459587', 'ls_provider': 'google_genai', 'ls_model_name': 'gemini-3-flash-preview', 'ls_model_type': 'chat', 'ls_temperature': 1.0})

=== Event 5 ===
Namespace: ()
Stream mode: updates
Data type: <class 'dict'>
Data: {'model': {'messages': [AIMessage(content=[], additional_kwargs={'function_call': {'name': 'task', 'arguments': '{"description": "Create a file named /hello.md with the content \\"hello world\\".", "subagent_type": "general-purpose"}'}, '__gemini_function_call_thought_signatures__': {'c878a688-84ed-4442-a104-328bab958a66': 'EsgDCsUDAb4+9vvCzM4Vkp2ZcMfxPhxI2nP9Ch6imAm6AkuN5mJP4P4vWkuxRpZDLjlSznSYVZJ7yTdcr/10dQ2t1YFahQyDmcFpDCv+sBJ3FOxu+5AfUhIAmBh96dSJVIOYqj8tFzLNRzQtI/SEOnU23mnZpzIiWJceBS1q9jwrh1SFI/CQW0895A1bfFrPBn4Y0vbFo1wkz2DcScpKAPicsBwtaliK2NiIQR/yR7hVLH3/j5KTLcFp1IebMqFo/9qgo8R5JyDTwUSZ3DbQLk4q24MENTwMoV83qYRh/YSFJXpsZxyqfXyvXER+3C+zcfrKFW7ziD4zKK6RfLojN4jQdowUofPo+9MQmZ/WKODoAYeEdwC6xCWL4ir6V3ivTo/6UVbQc5InQggqRpy8Zj5YsIbffNVLpsbJ+6Xo3LCeFMuvdXJY1bKMFlFsKWgjk7DvhMSig7Az39XPWk5xqO85WBrGjwcyK5td0j3ec8GxtkRxMDmFH6wjWc7U0T820W1m2ZdREZtr78wexB2QDMUIoGWG4Q1CwoVMnxh3ha0zrt6iBpw+eFay/b/2oPdWFgnOca0HW4c2akZgqAU7bwxBR1mbrNPHDjJ0'}}, response_metadata={'safety_ratings': [], 'finish_reason': 'STOP', 'model_name': 'gemini-3-flash-preview', 'model_provider': 'google_genai'}, name='main-agent', id='lc_run--019c2c9d-04c4-7c80-ad65-b0c6dcbde351', tool_calls=[{'name': 'task', 'args': {'description': 'Create a file named /hello.md with the content "hello world".', 'subagent_type': 'general-purpose'}, 'id': 'c878a688-84ed-4442-a104-328bab958a66', 'type': 'tool_call'}], invalid_tool_calls=[], usage_metadata={'input_tokens': 5008, 'output_tokens': 127, 'total_tokens': 5135, 'input_token_details': {'cache_read': 4048}, 'output_token_details': {'reasoning': 88}})]}}

=== Event 6 ===
Namespace: ()
Stream mode: updates
Data type: <class 'dict'>
Data: {'TodoListMiddleware.after_model': None}

=== Event 7 ===
Namespace: ('tools:ef5dc500-43a1-08c8-fa0a-f944175b4a1a',)
Stream mode: updates
Data type: <class 'dict'>
Data: {'PatchToolCallsMiddleware.before_agent': {'messages': Overwrite(value=[HumanMessage(content='Create a file named /hello.md with the content "hello world".', additional_kwargs={}, response_metadata={}, id='3bdde7c3-af61-4720-a49e-cc8beb91a8b0')])}}

=== Event 8 ===
Namespace: ('tools:ef5dc500-43a1-08c8-fa0a-f944175b4a1a',)
Stream mode: updates
Data type: <class 'dict'>
Data: {'SummarizationMiddleware.before_model': None}

=== Event 9 ===
Namespace: ('tools:ef5dc500-43a1-08c8-fa0a-f944175b4a1a',)
Stream mode: messages
Data type: <class 'tuple'>
Data: (AIMessageChunk(content=[], additional_kwargs={'function_call': {'name': 'write_file', 'arguments': '{"file_path": "/hello.md", "content": "hello world"}'}, '__gemini_function_call_thought_signatures__': {'bf6572c0-e6f4-45aa-b5fc-76295cf80346': 'EtUBCtIBAb4+9vvsf1ZXytGLs39oOZw25zTyast34MN9B5DQD5X9PCMiPFPZ/HonbQWivrlGsVO19bIVC+c4zURZ6YR3KWxJDPWWlpa84XJE3ly8rknlrX6lxIVqEN9AKbXIyAIpThccNAP4gTEzrM1J9Ok0TL3eKqlhTYlQTPraSuji/i/6GsxigWKyJleEnysalkdG9jok86GyvOJiYcHbXsOSO0e4pi2tLoxkSNZFf56rIG/EojdXW9WCBKBwtCCZHf6ZC0Du6Z50RXVr4B/0ZP+sND0R'}}, response_metadata={'safety_ratings': [], 'model_provider': 'google_genai'}, id='lc_run--019c2c9d-0da1-7d10-9b62-6e0d872b3eae', tool_calls=[{'name': 'write_file', 'args': {'file_path': '/hello.md', 'content': 'hello world'}, 'id': 'bf6572c0-e6f4-45aa-b5fc-76295cf80346', 'type': 'tool_call'}], invalid_tool_calls=[], usage_metadata={'input_tokens': 2777, 'output_tokens': 62, 'total_tokens': 2839, 'input_token_details': {'cache_read': 0}, 'output_token_details': {'reasoning': 34}}, tool_call_chunks=[{'name': 'write_file', 'args': '{"file_path": "/hello.md", "content": "hello world"}', 'id': 'bf6572c0-e6f4-45aa-b5fc-76295cf80346', 'index': None, 'type': 'tool_call_chunk'}]), {'lc_agent_name': 'general-purpose', 'thread_id': 'default', 'langgraph_step': 3, 'langgraph_node': 'model', 'langgraph_triggers': ('branch:to:model',), 'langgraph_path': ('__pregel_pull', 'model'), 'langgraph_checkpoint_ns': 'tools:ef5dc500-43a1-08c8-fa0a-f944175b4a1a|model:772cc94a-1f68-1afa-c51f-344fc45d4fcc', 'checkpoint_ns': 'tools:83a1d8a2-a30a-aecd-5ead-cf6e5b49442a', 'ls_provider': 'google_genai', 'ls_model_name': 'gemini-3-flash-preview', 'ls_model_type': 'chat', 'ls_temperature': 1.0})

=== Event 10 ===
Namespace: ('tools:ef5dc500-43a1-08c8-fa0a-f944175b4a1a',)
Stream mode: messages
Data type: <class 'tuple'>
Data: (AIMessageChunk(content=[], additional_kwargs={}, response_metadata={'finish_reason': 'STOP', 'model_name': 'gemini-3-flash-preview', 'safety_ratings': [], 'model_provider': 'google_genai'}, id='lc_run--019c2c9d-0da1-7d10-9b62-6e0d872b3eae', tool_calls=[], invalid_tool_calls=[], usage_metadata={'output_tokens': 0, 'input_token_details': {'cache_read': 2008}, 'input_tokens': 0, 'output_token_details': {'reasoning': 0}, 'total_tokens': 0}, tool_call_chunks=[]), {'lc_agent_name': 'general-purpose', 'thread_id': 'default', 'langgraph_step': 3, 'langgraph_node': 'model', 'langgraph_triggers': ('branch:to:model',), 'langgraph_path': ('__pregel_pull', 'model'), 'langgraph_checkpoint_ns': 'tools:ef5dc500-43a1-08c8-fa0a-f944175b4a1a|model:772cc94a-1f68-1afa-c51f-344fc45d4fcc', 'checkpoint_ns': 'tools:83a1d8a2-a30a-aecd-5ead-cf6e5b49442a', 'ls_provider': 'google_genai', 'ls_model_name': 'gemini-3-flash-preview', 'ls_model_type': 'chat', 'ls_temperature': 1.0})

=== Event 11 ===
Namespace: ('tools:ef5dc500-43a1-08c8-fa0a-f944175b4a1a',)
Stream mode: messages
Data type: <class 'tuple'>
Data: (AIMessageChunk(content=[], additional_kwargs={}, response_metadata={}, id='lc_run--019c2c9d-0da1-7d10-9b62-6e0d872b3eae', tool_calls=[], invalid_tool_calls=[], tool_call_chunks=[], chunk_position='last'), {'lc_agent_name': 'general-purpose', 'thread_id': 'default', 'langgraph_step': 3, 'langgraph_node': 'model', 'langgraph_triggers': ('branch:to:model',), 'langgraph_path': ('__pregel_pull', 'model'), 'langgraph_checkpoint_ns': 'tools:ef5dc500-43a1-08c8-fa0a-f944175b4a1a|model:772cc94a-1f68-1afa-c51f-344fc45d4fcc', 'checkpoint_ns': 'tools:83a1d8a2-a30a-aecd-5ead-cf6e5b49442a', 'ls_provider': 'google_genai', 'ls_model_name': 'gemini-3-flash-preview', 'ls_model_type': 'chat', 'ls_temperature': 1.0})

=== Event 12 ===
Namespace: ('tools:ef5dc500-43a1-08c8-fa0a-f944175b4a1a',)
Stream mode: updates
Data type: <class 'dict'>
Data: {'model': {'messages': [AIMessage(content=[], additional_kwargs={'function_call': {'name': 'write_file', 'arguments': '{"file_path": "/hello.md", "content": "hello world"}'}, '__gemini_function_call_thought_signatures__': {'bf6572c0-e6f4-45aa-b5fc-76295cf80346': 'EtUBCtIBAb4+9vvsf1ZXytGLs39oOZw25zTyast34MN9B5DQD5X9PCMiPFPZ/HonbQWivrlGsVO19bIVC+c4zURZ6YR3KWxJDPWWlpa84XJE3ly8rknlrX6lxIVqEN9AKbXIyAIpThccNAP4gTEzrM1J9Ok0TL3eKqlhTYlQTPraSuji/i/6GsxigWKyJleEnysalkdG9jok86GyvOJiYcHbXsOSO0e4pi2tLoxkSNZFf56rIG/EojdXW9WCBKBwtCCZHf6ZC0Du6Z50RXVr4B/0ZP+sND0R'}}, response_metadata={'safety_ratings': [], 'finish_reason': 'STOP', 'model_name': 'gemini-3-flash-preview', 'model_provider': 'google_genai'}, name='general-purpose', id='lc_run--019c2c9d-0da1-7d10-9b62-6e0d872b3eae', tool_calls=[{'name': 'write_file', 'args': {'file_path': '/hello.md', 'content': 'hello world'}, 'id': 'bf6572c0-e6f4-45aa-b5fc-76295cf80346', 'type': 'tool_call'}], invalid_tool_calls=[], usage_metadata={'input_tokens': 2777, 'output_tokens': 62, 'total_tokens': 2839, 'input_token_details': {'cache_read': 2008}, 'output_token_details': {'reasoning': 34}})]}}

=== Event 13 ===
Namespace: ('tools:ef5dc500-43a1-08c8-fa0a-f944175b4a1a',)
Stream mode: updates
Data type: <class 'dict'>
Data: {'TodoListMiddleware.after_model': None}

=== Event 14 ===
Namespace: ('tools:ef5dc500-43a1-08c8-fa0a-f944175b4a1a',)
Stream mode: messages
Data type: <class 'tuple'>
Data: (ToolMessage(content='Updated file /hello.md', name='write_file', id='441f4515-0237-47c8-a22d-1b3bdd882c87', tool_call_id='bf6572c0-e6f4-45aa-b5fc-76295cf80346'), {'lc_agent_name': 'general-purpose', 'thread_id': 'default', 'langgraph_step': 5, 'langgraph_node': 'tools', 'langgraph_triggers': ('__pregel_push',), 'langgraph_path': ('__pregel_push', 0, False), 'langgraph_checkpoint_ns': 'tools:ef5dc500-43a1-08c8-fa0a-f944175b4a1a|tools:b277c226-cd4f-68d5-0a6f-606e3ff9ab92', 'checkpoint_ns': 'tools:83a1d8a2-a30a-aecd-5ead-cf6e5b49442a'})

=== Event 15 ===
Namespace: ('tools:ef5dc500-43a1-08c8-fa0a-f944175b4a1a',)
Stream mode: updates
Data type: <class 'dict'>
Data: {'tools': {'files': {'/hello.md': {'content': ['hello world'], 'created_at': '2026-02-05T07:03:37.812971+00:00', 'modified_at': '2026-02-05T07:03:37.812971+00:00'}}, 'messages': [ToolMessage(content='Updated file /hello.md', name='write_file', id='441f4515-0237-47c8-a22d-1b3bdd882c87', tool_call_id='bf6572c0-e6f4-45aa-b5fc-76295cf80346')]}}

=== Event 16 ===
Namespace: ('tools:ef5dc500-43a1-08c8-fa0a-f944175b4a1a',)
Stream mode: updates
Data type: <class 'dict'>
Data: {'SummarizationMiddleware.before_model': None}

=== Event 17 ===
Namespace: ('tools:ef5dc500-43a1-08c8-fa0a-f944175b4a1a',)
Stream mode: messages
Data type: <class 'tuple'>
Data: (AIMessageChunk(content=[{'type': 'text', 'text': 'OK', 'index': 0}], additional_kwargs={}, response_metadata={'safety_ratings': [], 'model_provider': 'google_genai'}, id='lc_run--019c2c9d-1468-70b2-83c5-830308b569e5', tool_calls=[], invalid_tool_calls=[], usage_metadata={'input_tokens': 2824, 'output_tokens': 1, 'total_tokens': 2825, 'input_token_details': {'cache_read': 0}}, tool_call_chunks=[]), {'lc_agent_name': 'general-purpose', 'thread_id': 'default', 'langgraph_step': 7, 'langgraph_node': 'model', 'langgraph_triggers': ('branch:to:model',), 'langgraph_path': ('__pregel_pull', 'model'), 'langgraph_checkpoint_ns': 'tools:ef5dc500-43a1-08c8-fa0a-f944175b4a1a|model:27936c03-1a75-2eed-88cf-f3bf0ed26c4a', 'checkpoint_ns': 'tools:83a1d8a2-a30a-aecd-5ead-cf6e5b49442a', 'ls_provider': 'google_genai', 'ls_model_name': 'gemini-3-flash-preview', 'ls_model_type': 'chat', 'ls_temperature': 1.0})

=== Event 18 ===
Namespace: ('tools:ef5dc500-43a1-08c8-fa0a-f944175b4a1a',)
Stream mode: messages
Data type: <class 'tuple'>
Data: (AIMessageChunk(content=[{'type': 'text', 'text': '. I\'ve created the file `/hello.md` with the content "hello world".', 'index': 0}], additional_kwargs={}, response_metadata={'safety_ratings': [], 'model_provider': 'google_genai'}, id='lc_run--019c2c9d-1468-70b2-83c5-830308b569e5', tool_calls=[], invalid_tool_calls=[], usage_metadata={'output_tokens': 19, 'input_token_details': {'cache_read': 0}, 'input_tokens': 0, 'total_tokens': 19}, tool_call_chunks=[]), {'lc_agent_name': 'general-purpose', 'thread_id': 'default', 'langgraph_step': 7, 'langgraph_node': 'model', 'langgraph_triggers': ('branch:to:model',), 'langgraph_path': ('__pregel_pull', 'model'), 'langgraph_checkpoint_ns': 'tools:ef5dc500-43a1-08c8-fa0a-f944175b4a1a|model:27936c03-1a75-2eed-88cf-f3bf0ed26c4a', 'checkpoint_ns': 'tools:83a1d8a2-a30a-aecd-5ead-cf6e5b49442a', 'ls_provider': 'google_genai', 'ls_model_name': 'gemini-3-flash-preview', 'ls_model_type': 'chat', 'ls_temperature': 1.0})

=== Event 19 ===
Namespace: ('tools:ef5dc500-43a1-08c8-fa0a-f944175b4a1a',)
Stream mode: messages
Data type: <class 'tuple'>
Data: (AIMessageChunk(content=[], additional_kwargs={}, response_metadata={'finish_reason': 'STOP', 'model_name': 'gemini-3-flash-preview', 'safety_ratings': [], 'model_provider': 'google_genai'}, id='lc_run--019c2c9d-1468-70b2-83c5-830308b569e5', tool_calls=[], invalid_tool_calls=[], usage_metadata={'output_tokens': 0, 'input_token_details': {'cache_read': 2002}, 'input_tokens': 34, 'total_tokens': 34}, tool_call_chunks=[]), {'lc_agent_name': 'general-purpose', 'thread_id': 'default', 'langgraph_step': 7, 'langgraph_node': 'model', 'langgraph_triggers': ('branch:to:model',), 'langgraph_path': ('__pregel_pull', 'model'), 'langgraph_checkpoint_ns': 'tools:ef5dc500-43a1-08c8-fa0a-f944175b4a1a|model:27936c03-1a75-2eed-88cf-f3bf0ed26c4a', 'checkpoint_ns': 'tools:83a1d8a2-a30a-aecd-5ead-cf6e5b49442a', 'ls_provider': 'google_genai', 'ls_model_name': 'gemini-3-flash-preview', 'ls_model_type': 'chat', 'ls_temperature': 1.0})

=== Event 20 ===
Namespace: ('tools:ef5dc500-43a1-08c8-fa0a-f944175b4a1a',)
Stream mode: messages
Data type: <class 'tuple'>
Data: (AIMessageChunk(content=[], additional_kwargs={}, response_metadata={}, id='lc_run--019c2c9d-1468-70b2-83c5-830308b569e5', tool_calls=[], invalid_tool_calls=[], tool_call_chunks=[], chunk_position='last'), {'lc_agent_name': 'general-purpose', 'thread_id': 'default', 'langgraph_step': 7, 'langgraph_node': 'model', 'langgraph_triggers': ('branch:to:model',), 'langgraph_path': ('__pregel_pull', 'model'), 'langgraph_checkpoint_ns': 'tools:ef5dc500-43a1-08c8-fa0a-f944175b4a1a|model:27936c03-1a75-2eed-88cf-f3bf0ed26c4a', 'checkpoint_ns': 'tools:83a1d8a2-a30a-aecd-5ead-cf6e5b49442a', 'ls_provider': 'google_genai', 'ls_model_name': 'gemini-3-flash-preview', 'ls_model_type': 'chat', 'ls_temperature': 1.0})

=== Event 21 ===
Namespace: ('tools:ef5dc500-43a1-08c8-fa0a-f944175b4a1a',)
Stream mode: updates
Data type: <class 'dict'>
Data: {'model': {'messages': [AIMessage(content=[{'type': 'text', 'text': 'OK. I\'ve created the file `/hello.md` with the content "hello world".', 'index': 0}], additional_kwargs={}, response_metadata={'safety_ratings': [], 'finish_reason': 'STOP', 'model_name': 'gemini-3-flash-preview', 'model_provider': 'google_genai'}, name='general-purpose', id='lc_run--019c2c9d-1468-70b2-83c5-830308b569e5', tool_calls=[], invalid_tool_calls=[], usage_metadata={'input_tokens': 2858, 'output_tokens': 20, 'total_tokens': 2878, 'input_token_details': {'cache_read': 2002}})]}}

=== Event 22 ===
Namespace: ('tools:ef5dc500-43a1-08c8-fa0a-f944175b4a1a',)
Stream mode: updates
Data type: <class 'dict'>
Data: {'TodoListMiddleware.after_model': None}

=== Event 23 ===
Namespace: ()
Stream mode: messages
Data type: <class 'tuple'>
Data: (ToolMessage(content='OK. I\'ve created the file `/hello.md` with the content "hello world".', name='task', id='edbb6d90-2a4c-4b87-be0d-082fd34c9c3d', tool_call_id='c878a688-84ed-4442-a104-328bab958a66'), {'lc_agent_name': 'main-agent', 'thread_id': 'default', 'langgraph_step': 5, 'langgraph_node': 'tools', 'langgraph_triggers': ('__pregel_push',), 'langgraph_path': ('__pregel_push', 0, False), 'langgraph_checkpoint_ns': 'tools:ef5dc500-43a1-08c8-fa0a-f944175b4a1a'})

=== Event 24 ===
Namespace: ()
Stream mode: updates
Data type: <class 'dict'>
Data: {'tools': {'files': {'/hello.md': {'content': ['hello world'], 'created_at': '2026-02-05T07:03:37.812971+00:00', 'modified_at': '2026-02-05T07:03:37.812971+00:00'}}, 'messages': [ToolMessage(content='OK. I\'ve created the file `/hello.md` with the content "hello world".', name='task', id='edbb6d90-2a4c-4b87-be0d-082fd34c9c3d', tool_call_id='c878a688-84ed-4442-a104-328bab958a66')]}}

=== Event 25 ===
Namespace: ()
Stream mode: updates
Data type: <class 'dict'>
Data: {'SummarizationMiddleware.before_model': None}

=== Event 26 ===
Namespace: ()
Stream mode: messages
Data type: <class 'tuple'>
Data: (AIMessageChunk(content=[{'type': 'text', 'text': 'サブエージェントを使用して、`/hello.md` というファイルに', 'index': 0}], additional_kwargs={}, response_metadata={'safety_ratings': [], 'model_provider': 'google_genai'}, id='lc_run--019c2c9d-1966-78b3-b9ea-e4aea3c407a8', tool_calls=[], invalid_tool_calls=[], usage_metadata={'input_tokens': 5078, 'output_tokens': 42, 'total_tokens': 5120, 'input_token_details': {'cache_read': 0}, 'output_token_details': {'reasoning': 28}}, tool_call_chunks=[]), {'lc_agent_name': 'main-agent', 'thread_id': 'default', 'langgraph_step': 7, 'langgraph_node': 'model', 'langgraph_triggers': ('branch:to:model',), 'langgraph_path': ('__pregel_pull', 'model'), 'langgraph_checkpoint_ns': 'model:5e12062f-0d1d-64cc-c8c5-0a072873fc3f', 'checkpoint_ns': 'model:5e12062f-0d1d-64cc-c8c5-0a072873fc3f', 'ls_provider': 'google_genai', 'ls_model_name': 'gemini-3-flash-preview', 'ls_model_type': 'chat', 'ls_temperature': 1.0})

=== Event 27 ===
Namespace: ()
Stream mode: messages
Data type: <class 'tuple'>
Data: (AIMessageChunk(content=[{'type': 'text', 'text': ' "hello world" と書き込むタスクを完了しました。', 'index': 0}], additional_kwargs={}, response_metadata={'safety_ratings': [], 'model_provider': 'google_genai'}, id='lc_run--019c2c9d-1966-78b3-b9ea-e4aea3c407a8', tool_calls=[], invalid_tool_calls=[], usage_metadata={'output_tokens': 13, 'input_token_details': {'cache_read': 4042}, 'input_tokens': 88, 'output_token_details': {'reasoning': 0}, 'total_tokens': 101}, tool_call_chunks=[]), {'lc_agent_name': 'main-agent', 'thread_id': 'default', 'langgraph_step': 7, 'langgraph_node': 'model', 'langgraph_triggers': ('branch:to:model',), 'langgraph_path': ('__pregel_pull', 'model'), 'langgraph_checkpoint_ns': 'model:5e12062f-0d1d-64cc-c8c5-0a072873fc3f', 'checkpoint_ns': 'model:5e12062f-0d1d-64cc-c8c5-0a072873fc3f', 'ls_provider': 'google_genai', 'ls_model_name': 'gemini-3-flash-preview', 'ls_model_type': 'chat', 'ls_temperature': 1.0})

=== Event 28 ===
Namespace: ()
Stream mode: messages
Data type: <class 'tuple'>
Data: (AIMessageChunk(content=[{'type': 'text', 'text': '', 'extras': {'signature': 'Es0BCsoBAb4+9vsPCHiQZzqPSr26fm+ISbAjo8yc/pwwzWdDqSNpWYDT/2B/qs0K1+UXc8pT/sR/U3rPFbOWTtqRQ35jhGmeNwDwtdtbsNYVhY0FVEWiqTJU/GmRHChFhsRjlSaR/V54mZaqvWsSgi83F8gFlopURskekHq8qb90RaerE3DTl9c3QXy0/Tb4rDBI58TG3VzcjJECav56TPd0s8Sr+5ujdP97pvhnJS++I7QKymZdeLpaEqJynuNF3OeNm+ibmhCuYLeL5kY3Xg=='}, 'index': 0}], additional_kwargs={}, response_metadata={'finish_reason': 'STOP', 'model_name': 'gemini-3-flash-preview', 'safety_ratings': [], 'model_provider': 'google_genai'}, id='lc_run--019c2c9d-1966-78b3-b9ea-e4aea3c407a8', tool_calls=[], invalid_tool_calls=[], usage_metadata={'output_tokens': 0, 'input_token_details': {'cache_read': 0}, 'input_tokens': 0, 'output_token_details': {'reasoning': 0}, 'total_tokens': 0}, tool_call_chunks=[]), {'lc_agent_name': 'main-agent', 'thread_id': 'default', 'langgraph_step': 7, 'langgraph_node': 'model', 'langgraph_triggers': ('branch:to:model',), 'langgraph_path': ('__pregel_pull', 'model'), 'langgraph_checkpoint_ns': 'model:5e12062f-0d1d-64cc-c8c5-0a072873fc3f', 'checkpoint_ns': 'model:5e12062f-0d1d-64cc-c8c5-0a072873fc3f', 'ls_provider': 'google_genai', 'ls_model_name': 'gemini-3-flash-preview', 'ls_model_type': 'chat', 'ls_temperature': 1.0})

=== Event 29 ===
Namespace: ()
Stream mode: messages
Data type: <class 'tuple'>
Data: (AIMessageChunk(content=[], additional_kwargs={}, response_metadata={}, id='lc_run--019c2c9d-1966-78b3-b9ea-e4aea3c407a8', tool_calls=[], invalid_tool_calls=[], tool_call_chunks=[], chunk_position='last'), {'lc_agent_name': 'main-agent', 'thread_id': 'default', 'langgraph_step': 7, 'langgraph_node': 'model', 'langgraph_triggers': ('branch:to:model',), 'langgraph_path': ('__pregel_pull', 'model'), 'langgraph_checkpoint_ns': 'model:5e12062f-0d1d-64cc-c8c5-0a072873fc3f', 'checkpoint_ns': 'model:5e12062f-0d1d-64cc-c8c5-0a072873fc3f', 'ls_provider': 'google_genai', 'ls_model_name': 'gemini-3-flash-preview', 'ls_model_type': 'chat', 'ls_temperature': 1.0})

=== Event 30 ===
Namespace: ()
Stream mode: updates
Data type: <class 'dict'>
Data: {'model': {'messages': [AIMessage(content=[{'type': 'text', 'text': 'サブエージェントを使用して、`/hello.md` というファイルに "hello world" と書き込むタスクを完了しました。', 'index': 0, 'extras': {'signature': 'Es0BCsoBAb4+9vsPCHiQZzqPSr26fm+ISbAjo8yc/pwwzWdDqSNpWYDT/2B/qs0K1+UXc8pT/sR/U3rPFbOWTtqRQ35jhGmeNwDwtdtbsNYVhY0FVEWiqTJU/GmRHChFhsRjlSaR/V54mZaqvWsSgi83F8gFlopURskekHq8qb90RaerE3DTl9c3QXy0/Tb4rDBI58TG3VzcjJECav56TPd0s8Sr+5ujdP97pvhnJS++I7QKymZdeLpaEqJynuNF3OeNm+ibmhCuYLeL5kY3Xg=='}}], additional_kwargs={}, response_metadata={'safety_ratings': [], 'finish_reason': 'STOP', 'model_name': 'gemini-3-flash-preview', 'model_provider': 'google_genai'}, name='main-agent', id='lc_run--019c2c9d-1966-78b3-b9ea-e4aea3c407a8', tool_calls=[], invalid_tool_calls=[], usage_metadata={'input_tokens': 5166, 'output_tokens': 55, 'total_tokens': 5221, 'input_token_details': {'cache_read': 4042}, 'output_token_details': {'reasoning': 28}})]}}

=== Event 31 ===
Namespace: ()
Stream mode: updates
Data type: <class 'dict'>
Data: {'TodoListMiddleware.after_model': None}

---

dev-deepagents-webapp$ curl "http://localhost:8080/stream?mode=replay&recording=test2.pkl"
data: {"event_type":"tool_call","timestamp":"2026-02-05T22:20:44.832679","agent_id":"main","agent_name":"main-agent","tool_name":"task","tool_args":{}}

data: {"event_type":"tool_call","timestamp":"2026-02-05T22:20:44.843498","agent_id":"sub_ef5dc500","agent_name":"general-purpose","tool_name":"write_file","tool_args":{}}

data: {"event_type":"thinking","timestamp":"2026-02-05T22:20:44.854327","agent_id":"sub_ef5dc500","agent_name":"general-purpose","content":"Updated file /hello.md"}

data: {"event_type":"tool_result","timestamp":"2026-02-05T22:20:44.865152","agent_id":"sub_ef5dc500","agent_name":"general-purpose","tool_name":"write_file","display_message":"filename.txt を作成しました"}

data: {"event_type":"thinking","timestamp":"2026-02-05T22:20:44.876096","agent_id":"sub_ef5dc500","agent_name":"general-purpose","content":"OK"}

data: {"event_type":"thinking","timestamp":"2026-02-05T22:20:44.887021","agent_id":"sub_ef5dc500","agent_name":"general-purpose","content":". I've created the file `/hello.md` with the content \"hello world\"."}

data: {"event_type":"thinking","timestamp":"2026-02-05T22:20:44.898178","agent_id":"main","agent_name":"main-agent","content":"OK. I've created the file `/hello.md` with the content \"hello world\"."}

data: {"event_type":"tool_result","timestamp":"2026-02-05T22:20:44.909258","agent_id":"main","agent_name":"main-agent","tool_name":"task","display_message":null}

data: {"event_type":"thinking","timestamp":"2026-02-05T22:20:44.920419","agent_id":"main","agent_name":"main-agent","content":"サブエージェントを使用して、`/hello.md` というファイルに"}

data: {"event_type":"thinking","timestamp":"2026-02-05T22:20:44.931413","agent_id":"main","agent_name":"main-agent","content":" \"hello world\" と書き込むタスクを完了しました。"}