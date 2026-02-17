import maya.cmds as cmds


class UvTransfer:
    def __init__(self):
        self.window_id = "uvTransferTool"
        self.source_sel = None
        self.target_sel = []

    def show_ui(self):
        """Creates the floating window."""
        if cmds.window(self.window_id, exists=True):
            cmds.deleteUI(self.window_id)

        cmds.window(self.window_id, title="SRB UV Transfer", widthHeight=(250, 120))
        cmds.columnLayout(
            adjustableColumn=True, rowSpacing=10, columnOffset=["both", 10]
        )

        cmds.text(
            label="1. Select targets\n2. Select source last", align="center", height=40
        )

        # We use a lambda to call our own internal method
        cmds.button(
            label="Transfer UVs (Component)",
            command=lambda x: self.execute_from_ui(space=4),
            bgc=[0.2, 0.4, 0.2],
        )  # Optional: Dark green color

        cmds.button(
            label="Transfer UVs (World)",
            command=lambda x: self.execute_from_ui(space=0),
        )

        cmds.showWindow(self.window_id)

    def execute_from_ui(self, space):
        """Bridge between UI click and logic execution."""
        # Refresh selection based on what's currently selected in viewport
        current_sel = cmds.ls(sl=True, flatten=True)

        # Reuse your logic methods
        if self.selects_target_src_logic(current_sel):
            self.transfer_UVs_logic(space)

    def selects_target_src_logic(self, sel):
        if len(sel) < 2:
            cmds.warning("Select at least one target and one source.")
            return False
        self.source_sel = sel[-1]
        self.target_sel = sel[:-1]
        return True

    def transfer_UVs_logic(self, space):
        for tar in self.target_sel:
            try:
                cmds.transferAttributes(
                    self.source_sel, tar, transferUVs=2, sampleSpace=space
                )
                cmds.delete(tar, ch=True)
                print(f"Success: {tar}")
            except Exception as e:
                cmds.warning(f"Error on {tar}: {e}")


# To run the tool:
# ui_tool = UvTransfer()
# ui_tool.show_ui()
# ui_tool = UvTransfer()
# ui_tool.show_ui()
