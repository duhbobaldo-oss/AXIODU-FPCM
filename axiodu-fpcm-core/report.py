"""Render the deterministic engine result as Markdown."""

LABELS = {'human_approved': ('اختيار معتمد بشريًا', 'Human-approved selection'), 'unknown_competitor':('تعليق الاختيار حتى اكتمال تقييم المنافس', 'Selection suspended pending competitor assessment'), 'high':('عالية', 'High'), 'medium':('متوسطة', 'Medium'), 'low':('ضعيفة', 'Low'), 'unknown':('غير محددة', 'Unknown'),
      'possible':('ممكن', 'Possible'), 'impossible':('غير ممكن', 'Impossible'), 'met':('محقق', 'Met'), 'unmet':('غير محقق', 'Unmet'),
      'problem_solved':('مسار الحلول', 'Direct solutions'), 'dilemma':('مسار المعضلات والبدائل', 'Dilemmas and alternatives'),
      'pending':('قيد التحقق', 'Pending'), 'awaiting_direct_assessment':('تقييم الحلول غير مكتمل', 'Direct assessment incomplete'),
      'risk_unknown':('المخاطر غير محددة', 'Risk unknown'), 'no_adequate_option':('لا يوجد خيار كافٍ مثبت', 'No proven adequate option'),
      'equal_risk_options':('تعادل الخيارات', 'Equal risk'), 'risk_comparison_incomplete':('مقارنة المخاطر غير مكتملة', 'Risk comparison incomplete'),
      'selected_by_proposed_policy':('اختيار وفق السياسة المقترحة', 'Experimental selection'),
      'selection_requires_approval':('خيارات كافية متعددة تتطلب اختيار من المستخدم', 'Multiple adequate options require user selection'),
      'sole_adequate_option':('الخيار الكافي الوحيد ذو المخاطر المحددة', 'Sole adequate option with known risk')}


def md(result, lang='ar'):
    def tr(ar, en):
        return en if lang == 'en' else ar

    labels = {key: tr(*pair) for key, pair in LABELS.items()}

    def cell(x):
        return ' '.join(str(x).splitlines()).replace('\\', '\\\\').replace('|', '\\|')
    def table(headers, rows):
        return '\n'.join(['| '+' | '.join(map(cell,headers))+' |','| '+' | '.join(['---']*len(headers))+' |']+['| '+' | '.join(map(cell,row))+' |' for row in rows])
    def opts(options, pid):
        for o in options:
            yield (pid, o['id'], o['description'], labels[o['feasibility']], labels[o['risk']],
                   tr('؛ ', ', ').join(f'{k}: {labels[v]}' for k,v in o['coverage'].items()), o['evidence'])
    def preliminary_risk(row):
        candidate = row.get('preliminary_candidate')
        if candidate is None:
            return '—'
        options = row['dilemma']['alternatives'] if row['dilemma'] else row['solutions']
        return labels[next(option['risk'] for option in options if option['id'] == candidate)]

    rows = result['problems']
    by_id = {row['id']: row for row in rows}
    drows = [by_id[pid] for pid in result['dilemma_order']]
    ratio = result['path']['completeness_ratio']
    coverage = tr('غير معرّف (لا توجد مشكلات)', 'Undefined (no problems)') if ratio is None else str(ratio)
    policy = (tr('سياسة الاختيار (الأقل مخاطرة مع إيقاف الاختيار عند التعادل أو نقص التقييم) مقترح v0.1.0 غير معتمد.', 'Experimental risk ranking is unapproved.')
              if result['path']['selection_policy'] == 'experimental_replay'
              else tr('عند وجود خيارات كافية متعددة، يتطلب تحديد أحدها اختيار من المستخدم؛ تبقى المقارنة متاحة في الجداول.', 'Multiple adequate options require user selection. Compare them in the tables.'))
    out = [tr('# تقرير AXIODU FPCM', '# AXIODU FPCM report'),
           '**AXIODU — Four-Pillar Crisis Management (FPCM)**\n\n'
           '**Developed, presented and published by AXIODU**\n\n'
           '[AXIODU](https://axiodu.com/)',
           tr('النطاق: ', 'Scope: ')+cell(result['scope']), tr('## 1. المشكلات', '## 1. Problems'), table([tr('الرمز', 'ID'),tr('المشكلة', 'Problem'),tr('الأهمية', 'Priority'),tr('المتطلبات الأساسية', 'Requirements'),tr('الدليل', 'Evidence')],[(p['id'],p['description'],labels[p['priority']],tr('؛ ', ', ').join(p['requirements']),p['evidence']) for p in rows]),
           tr('## 2. الحلول', '## 2. Solutions'),table([tr('المشكلة', 'Problem'),tr('الرمز', 'ID'),tr('الحل', 'Solution'),tr('الإمكانية', 'Feasibility'),tr('المخاطر', 'Risk'),tr('تحقيق المتطلبات', 'Coverage'),tr('الدليل', 'Evidence')],[r for p in rows for r in opts(p['solutions'],p['id'])]),
           tr('## 3. المعضلات', '## 3. Dilemmas'),table([tr('المشكلة الأصلية', 'Original problem'),tr('المعضلة', 'Dilemma'),tr('الأهمية', 'Priority'),tr('سبب تعذر الحل', 'Reason for escalation'),tr('الدليل', 'Evidence')],[(p['id'],p['dilemma']['description'],labels[p['dilemma']['priority']],p['exhaustion_evidence'],p['dilemma']['evidence']) for p in drows]),
           tr('## 4. البدائل', '## 4. Alternatives'),table([tr('المعضلة المرتبطة بـ', 'Related dilemma'),tr('الرمز', 'ID'),tr('البديل', 'Alternative'),tr('الإمكانية', 'Feasibility'),tr('المخاطر', 'Risk'),tr('تحقيق المتطلبات', 'Coverage'),tr('الدليل', 'Evidence')],[r for p in drows for r in opts(p['dilemma']['alternatives'],p['id'])]),
           tr('## 5. حصيلة التقييم', '## 5. Assessment'),table([tr('المشكلة', 'Problem'),tr('المسار', 'Route'),tr('الاختيار', 'Selection'),tr('مرشح مبدئي', 'Preliminary candidate'),tr('مخاطر المرشح المبدئي', 'Preliminary risk'),tr('حالة الاختيار', 'Selection status')],[(p['id'], labels[p['route']],p['selection']['id'] if p['selection'] else '—',p.get('preliminary_candidate') or '—',preliminary_risk(p),labels[p['selection_reason']]) for p in rows]),
           tr('## 6. المسار النهائي المقترح', '## 6. Proposed path'), tr('معامل اكتمال المسار q = ', 'Path completeness q = ')+coverage, tr('مكتمل من حيث تغطية الحالات الفردية، وليس إثباتًا لنجاح التنفيذ.', 'All cases covered individually. Execution success remains unverified.') if result['path']['status']=='complete_candidate' else tr('غير مكتمل: لا يجوز اعتباره مسارًا نهائيًا مكتملًا.', 'Incomplete path. Unresolved cases remain.'), table([tr('المشكلة الأصلية', 'Original problem'),tr('المسار', 'Route'),tr('الإجراء', 'Action'),tr('المخاطر', 'Risk')],[(s['problem_id'], labels[s['route']], s['option']['description'], labels[s['option']['risk']]) for s in result['path']['steps']]),
           tr('أعلى مخاطر فردية للمسار: ', 'Maximum individual risk: ')+labels.get(result['path']['max_individual_risk'],tr('غير محددة', 'Unknown'))+tr('. هذه ليست مخاطرة تراكمية.', '. This measures individual risk only.'), policy]
    approvals = [(row['id'], row['approval']['approved_option'], row['approval']['source'])
                 for row in rows if row.get('approval')]
    if approvals:
        out.extend([tr('### الموافقات البشرية', '### Human approvals'),
                    table([tr('المشكلة', 'Problem'), tr('الخيار', 'Option'), tr('المصدر', 'Source')], approvals)])
    integrity = result['path'].get('integrity')
    if integrity:
        out.append(tr('### سلامة المسار', '### Path integrity'))
        if integrity['selected_conflicts']:
            out.append(tr('المسار يحتوي على تعارضات مثبتة بين الخيارات المختارة.',
                          'The path contains documented conflicts between selected options.'))
        else:
            out.append(tr('التوافق غير متحقق منه.', 'Compatibility is unverified.'))
        def endpoint_label(endpoint):
            return endpoint['problem_id'] + '/' + endpoint['option_id']

        def edge_label(edge):
            left, right = edge['left'], edge['right']
            return left['problem_id'], left['option_id'], right['problem_id'], right['option_id']

        active = {edge_label(edge) for edge in integrity['selected_conflicts']}
        edges = [(endpoint_label(edge['left']), endpoint_label(edge['right']), tr('نعم', 'Yes') if edge_label(edge) in active else tr('لا', 'No'),
                  edge['evidence']) for edge in integrity['recorded_conflicts']]
        if edges:
            out.append(table([tr('الطرف الأول', 'First option'), tr('الطرف الثاني', 'Second option'),
                              tr('في المسار', 'On path'), tr('الدليل', 'Evidence')], edges))
    return '\n\n'.join(out)+'\n'
