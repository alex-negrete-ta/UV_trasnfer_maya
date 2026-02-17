import maya.cmds as cmds

# Create the object selector.


class UvTransfer:
    def __init__(self, sel):
        # Grabs the selection from maya.
        # If no selection is passed, we grab it automatically
        self.sel = sel if sel else cmds.ls(sl=True, flatten=True)
        self.source_sel = None
        self.target_sel = []

    def selects_target_src(self, sel):
        """
        Grabs the source object and the target objects of the selection.

        The last item you selected on a list is the selection while the rest are target objects.

        :param self: The instance of the UVTrasnfer tool.
        :param sel: (list) The maya list of cmds of the list of selections to separate into two objects.
        """
        # Verifies there is at least a selection.
        if not sel:
            print("You have not selected anything.")
            cmds.warning("You have not selected anything.")
            return

        # Verifies that there is more than two items in the selection
        elif len(sel) < 2:
            print("Select a target and a source.")
            cmds.warning("Select a target and a source.")
            return

        # Selects the source selection and the target objects.
        self.source_sel = sel[-1]
        self.target_sel = sel[:-1]
        return True

    def trasnfer_UVs(self, src, target, space=4):
        # Verifies there is both a src and target selected.
        if not src or not target:
            print(f"Missing arguments in src \n {src} \n  and target. \n {target}. \n")
            cmds.warning(
                f"Missing arguments in src \n {src} \n  and target. \n {target}. \n"
            )
            return

        # Prints the lists.
        print(f"Source: {src}")
        print(f"Target: {target}")

        # Transfer the parameters.
        for tar in target:
            try:
                # Trasnfers the attributes from the src selection to the tar in targets.
                cmds.transferAttributes(
                    src,
                    tar,
                    transferPositions=False,
                    transferNormals=False,
                    transferUVs=2,
                    sampleSpace=space,
                    searchMethod=3,  # 3 = Closest to point
                    flipUVs=0,
                )
                print(f"Successfully transferred UVs to: {target}")
                cmds.delete(tar, ch=True)

            except Exception as e:
                cmds.error(f"Failed to transfer to {target}: {str(e)}")

        return True
